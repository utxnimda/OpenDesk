"""Partner RPCs. The partner owns its identity, topics and memory across views."""
from __future__ import annotations

import atexit
from dataclasses import dataclass, field
import os
from pathlib import Path
import sqlite3
import threading
from uuid import uuid4

from opendesk_worker.protocol import ProtocolError
from opendesk_worker.registry import MethodRegistry, MethodResult

from . import bilibili
from .outing_activity import OutingActivity
from .provider import Connection, ProviderError
from .reply_drafts import ReplyDrafts
from .store import PartnerStore, StoreError
from .thinking import reply_to_chat


@dataclass
class ActiveTurn:
    id: str
    topic_id: str
    stop: threading.Event = field(default_factory=threading.Event)
    text: str = ""
    status: str = "running"
    error: str = ""
    thread: threading.Thread | None = None

    def view(self):
        return {"id": self.id, "topicId": self.topic_id, "status": self.status,
                "text": self.text, "error": self.error}


@dataclass
class ModelLookup:
    id: str = field(default_factory=lambda: uuid4().hex)
    stop: threading.Event = field(default_factory=threading.Event)
    thread: threading.Thread | None = None
    result: dict = field(default_factory=lambda: {"status": "loading"})


class PartnerService:
    def __init__(self, store, connection):
        self.connection = connection
        self.store = store
        self.reply_drafts = ReplyDrafts(store.outings, connection)
        self.lock = threading.RLock()
        self.active: ActiveTurn | None = None
        self.lookup: ModelLookup | None = None
        self.outing_activity = OutingActivity(store.outings, connection, self.lock)
        self._catalog_thread: threading.Thread | None = None
        self._queued_lookup: tuple[ModelLookup, dict] | None = None
        self.closed = False

    def _idle(self):
        if self.active and self.active.status in ("running", "cancelling"):
            raise ProtocolError("PARTNER_BUSY", "伙伴正在回复，请等待结束或先停止这次回复。")

    def state(self, p):
        with self.lock:
            view = self.store.state(p.get("topicId"), p.get("beforeMessageId"))
            view["connection"] = self.connection.public()
            view["outingSchedule"] = self.store.outing_schedule.view()
            latest = view["latestTurn"]
            view["latestTurn"] = self._persisted_run(latest) if latest else None
            if self.active and self.active.status in ("running", "cancelling"):
                view["run"] = self.active.view()
            else:
                view["run"] = view["latestTurn"]
            return view

    def profile(self, p):
        with self.lock:
            self._idle()
            changes = {}
            if "examples" in p:
                changes["examples"] = p["examples"]
            if "avatarPixels" in p:
                changes["avatar_pixels"] = p["avatarPixels"]
            return self.store.save_persona(p["name"], p["personality"], **changes)

    def configure_connection(self, p):
        with self.lock:
            self._idle()
            saved = self.connection.save(p["baseUrl"], p["model"], p.get("apiKey"))
            self._invalidate_lookup()
            return saved

    def _invalidate_lookup(self):
        if self.lookup:
            self.lookup.stop.set()
        self._queued_lookup = None

    def connections(self, p):
        return self.connection.profiles()

    def set_inference_mode(self, params):
        with self.lock:
            self._idle()
            return self.connection.set_inference_mode(params["inferenceMode"])

    def select_source(self, params):
        with self.lock:
            self._idle()
            result = self.connection.select_source(params["source"])
            self._invalidate_lookup()
            return result

    def upsert_connection(self, p):
        with self.lock:
            self._idle()
            saved = self.connection.save_profile(p["id"], p["name"], p["baseUrl"], p["model"],
                                                 p.get("apiKey"), create=p["create"])
            self._invalidate_lookup()
            return saved

    def select_connection(self, p):
        with self.lock:
            self._idle()
            saved = self.connection.select_profile(p["id"])
            self._invalidate_lookup()
            return saved

    def catalog(self, p):
        return {"models": self.connection.cache_for(p["id"])}

    def models(self, p):
        # The host uses short worker RPCs; a slow provider must not block the channel.
        with self.lock:
            self._idle()
            if self.closed:
                raise ProtocolError("PARTNER_CLOSED", "页签正在关闭。")
            if self._catalog_thread and self.lookup and not self.lookup.stop.is_set():
                if "profileId" not in p:
                    raise ProtocolError("CATALOG_BUSY", "上一次读取还在进行，请稍后重试。")
                self._invalidate_lookup()
            job = ModelLookup()
            self.lookup = job
            if self._catalog_thread:
                # A switch cancels the old HTTP read. Queue only the newly selected API.
                job.thread = self._catalog_thread
                self._queued_lookup = (job, p)
                return {"id": job.id}
            job.thread = self._catalog_thread = threading.Thread(target=self._read_models,
                                                                  args=(job, p), daemon=True)
            try:
                job.thread.start()
            except RuntimeError:
                self.lookup = None
                self._catalog_thread = None
                raise ProtocolError("CATALOG_START", "无法开始读取模型，请重试。") from None
            return {"id": job.id}

    def _read_models(self, job, params):
        while True:
            try:
                # Omitted ID preserves the old RPC; explicit null means a new, unsaved API.
                target = {"profile_id": params["profileId"]} if "profileId" in params else {}
                models = self.connection.list_models(params["baseUrl"], params.get("apiKey"),
                                                     cancelled=job.stop, **target)
                result = {"status": "ready", "models": models}
            except ProviderError as exc:
                result = {"status": "failed", "error": str(exc)}
            except Exception:
                result = {"status": "failed", "error": "读取模型失败，请检查连接后重试。"}
            with self.lock:
                if not job.stop.is_set() and self.lookup is job and not self.closed:
                    job.result = result
                if not self._queued_lookup or self.closed:
                    self._catalog_thread = None
                    return
                job, params = self._queued_lookup
                self._queued_lookup = None

    def models_result(self, p):
        with self.lock:
            if not self.lookup or self.lookup.id != p["id"] or self.lookup.stop.is_set():
                raise ProtocolError("CATALOG_STALE", "模型目录已失效，请重新读取。")
            return dict(self.lookup.result)

    def topic(self, p):
        with self.lock:
            self._idle()
            return self.store.new_topic(p["title"])

    def remember(self, p):
        with self.lock:
            self._idle()
            return self.store.save_memory(p["text"], source_message_id=p.get("sourceMessageId"))

    def revise(self, p):
        with self.lock:
            self._idle()
            return self.store.save_memory(p["text"], memory_id=p["id"])

    def forget(self, p):
        with self.lock:
            self._idle()
            self.store.forget_memory(p["id"])
            return {"forgotten": True}

    def suggestion(self, p):
        with self.lock:
            self._idle()
            return self.store.decide_suggestion(p["id"], p["decision"])

    def share(self, p):
        with self.lock:
            self._idle()
            return self.store.share_experience(p["title"], p["excerpt"], p["url"], p["impression"], p["requestId"])

    def edit_experience(self, p):
        with self.lock:
            self._idle()
            return self.store.edit_experience(p["id"], p["title"], p["excerpt"], p["url"], p["impression"])

    def remove_experience(self, p):
        with self.lock:
            self._idle()
            self.store.remove_experience(p["id"])
            return {"removed": True}

    def outing_state(self, _params):
        return self.outing_activity.state()

    def outing_memories(self, params):
        return self.store.outings.memories(params.get("beforeId"), params.get("readId"))

    def forget_outing(self, params):
        with self.lock:
            self._idle()
            self.store.outings.forget(params["id"])
            return {"forgotten": True}

    def outing_interests(self, params):
        return self.store.outings.save_interests(params["interests"])

    def abandon_followup(self, params):
        with self.lock:
            return {"followup": self.store.outings.abandon_followup(params["sourceId"])}

    def reply_notes(self, params):
        return {"entries": self.reply_drafts.notes(params["readId"])}

    def draft_reply(self, params):
        return self.reply_drafts.begin(params["readId"], params["requestId"], params["incoming"])

    def outing_run(self, params):
        return self.outing_activity.run(params["id"])

    def outing_start(self, params):
        with self.lock:
            if self.closed:
                raise ProtocolError("PARTNER_CLOSED", "页签正在关闭。")
            try:
                bvid = bilibili.target_bvid(params["target"]) if "target" in params else None
            except bilibili.BilibiliError as exc:
                raise ProtocolError(exc.code, str(exc)) from None
            return {"id": self.outing_activity.start(params["requestId"], bvid)}

    def configure_schedule(self, params):
        with self.lock:
            return self.store.outing_schedule.configure(params["enabled"])

    def tick_schedule(self, _params):
        with self.lock:
            schedule = self.store.outing_schedule
            result = {"schedule": schedule.view(), "startedId": None}
            if (self.closed or self.outing_activity.busy or
                    self.active and self.active.status in ("running", "cancelling")):
                return result
            identity = schedule.reserve()
            if identity:
                result["startedId"] = self.outing_activity.start(identity)
                result["schedule"] = schedule.view()
            return result

    def _require_chat_connection(self):
        config = self.connection.public()
        if config.get("source") == "shared" and not config["ready"]:
            raise ProtocolError("CONNECTION_REQUIRED", config.get("sourceError") or "请在 OpenDesk 设置的「通用 AI」中配置可用连接。")
        if config.get("source") != "shared" and (not config["model"] or not config["hasKey"]):
            raise ProtocolError("CONNECTION_REQUIRED", "请先在「连接设置」填写模型和 API Key。")

    def send(self, p):
        topic_id, text, request_id = p["topicId"], p["text"], p["requestId"]
        if "outingReadId" in p and not isinstance(p["outingReadId"], str):
            raise ProtocolError("INVALID_PARAMS", "请选择有效的外出经历。")
        with self.lock:
            if isinstance(text, str) and text.strip().startswith(("记住：", "记住:")):
                if "outingReadId" in p:
                    raise ProtocolError("INVALID_PARAMS", "请移除阅读引用后再使用「记住」命令。")
                command = text.strip()
                result = self.store.remember_turn(topic_id, text, request_id, command[3:].strip())
                return {"id": result["id"]}
            entry = self.store.begin_turn(topic_id, text, request_id, p.get("outingReadId"),
                                          check_connection=self._require_chat_connection)
            if not entry["created"]:
                return {"id": entry["id"]}
            active = ActiveTurn(entry["id"], topic_id)
            self.active = active
            try:
                active.thread = threading.Thread(target=self._reply, args=(active,), daemon=True)
                active.thread.start()
            except RuntimeError:
                self._finish(active, "failed", "", "无法开始本次回复，请重新发送。")
            return {"id": active.id}

    def _reply(self, active):
        def delta(fragment):
            with self.lock:
                if not self.closed and not active.stop.is_set():
                    active.text += fragment

        try:
            context = self.store.prompt(active.id)
            text = reply_to_chat(self.connection, context, delta, active.stop)
            status, error = "completed", ""
        except (ProviderError, StoreError) as exc:
            text, status, error = "", "failed", str(exc)
        except Exception:
            text, status, error = "", "failed", "本次回复失败，请检查连接设置后重试。"
        with self.lock:
            if self.closed:
                return
            if active.stop.is_set():
                status, text, error = "cancelled", "", ""
            self._finish(active, status, text, error)

    def _finish(self, active, status, text, error):
        try:
            self.store.finish_turn(active.id, status, error or text)
        except (StoreError, sqlite3.Error, OSError):
            status, text, error = "failed", "", "本轮结果未能保存，请检查本地数据目录后重新打开页签。"
        active.status, active.text, active.error = status, text, error

    def run(self, p):
        with self.lock:
            if self.active and self.active.id == p["id"]:
                return self.active.view()
            return self._persisted_run(self.store.turn(p["id"]))

    @staticmethod
    def _persisted_run(turn):
        if turn["status"] == "failed":
            return {**turn, "error": turn["text"], "text": ""}
        return turn

    def cancel(self, p):
        with self.lock:
            if self.active and self.active.id == p["id"] and self.active.status == "running":
                self.active.status = "cancelling"
                self.active.stop.set()
            return self.run(p)

    def close(self):
        with self.lock:
            if self.closed:
                return
            self.closed = True
            outing = self.outing_activity.request_stop()
            lookup = self.lookup
            self._invalidate_lookup()
            active = self.active
            if active and active.status in ("running", "cancelling"):
                active.stop.set()
                self._finish(active, "interrupted", "", "")
        if active and active.thread and active.thread.is_alive():
            active.thread.join(timeout=0.5)
        if lookup and lookup.thread and lookup.thread.is_alive():
            lookup.thread.join(timeout=0.5)
        try:
            self.reply_drafts.close()
            self.outing_activity.finish_stop(outing)
        finally:
            self.store.close()


# Each RPC has a bounded request shape. Plugin data is opened on the first business call.
METHODS = {
    "partner.outing.replies": (PartnerService.reply_notes, ("readId",), ()),
    "partner.outing.reply": (PartnerService.draft_reply, ("readId","requestId","incoming"), ()),
    "partner.outing.schedule": (PartnerService.configure_schedule, ("enabled",), ()),
    "partner.outing.tick": (PartnerService.tick_schedule, (), ()),
    "partner.state": (PartnerService.state, (), ("topicId", "beforeMessageId")),
    "partner.profile": (PartnerService.profile, ("name", "personality"), ("examples", "avatarPixels")),
    "partner.connection": (PartnerService.configure_connection, ("baseUrl", "model"), ("apiKey",)),
    "partner.connections": (PartnerService.connections, (), ()),
    "partner.inference.set": (PartnerService.set_inference_mode, ("inferenceMode",), ()),
    "partner.connection.source": (PartnerService.select_source, ("source",), ()),
    "partner.connection.select": (PartnerService.select_connection, ("id",), ()),
    "partner.connection.upsert": (PartnerService.upsert_connection, ("id", "create", "name", "baseUrl", "model"), ("apiKey",)),
    "partner.catalog": (PartnerService.catalog, ("id",), ()),
    "partner.models": (PartnerService.models, ("baseUrl",), ("apiKey", "profileId")),
    "partner.models.result": (PartnerService.models_result, ("id",), ()),
    "partner.topic": (PartnerService.topic, ("title",), ()),
    "partner.remember": (PartnerService.remember, ("text",), ("sourceMessageId",)),
    "partner.revise": (PartnerService.revise, ("id", "text"), ()),
    "partner.forget": (PartnerService.forget, ("id",), ()),
    "partner.suggestion": (PartnerService.suggestion, ("id", "decision"), ()),
    "partner.share": (PartnerService.share, ("title", "excerpt", "url", "impression", "requestId"), ()),
    "partner.experience.edit": (PartnerService.edit_experience, ("id", "title", "excerpt", "url", "impression"), ()),
    "partner.experience.remove": (PartnerService.remove_experience, ("id",), ()),
    "partner.outing.state": (PartnerService.outing_state, (), ()),
    "partner.outing.memories": (PartnerService.outing_memories, (), ("beforeId", "readId")),
    "partner.outing.forget": (PartnerService.forget_outing, ("id",), ()),
    "partner.outing.followup.abandon": (PartnerService.abandon_followup, ("sourceId",), ()),
    "partner.outing.interests": (PartnerService.outing_interests, ("interests",), ()),
    "partner.outing.start": (PartnerService.outing_start, ("requestId",), ("target",)),
    "partner.outing.run": (PartnerService.outing_run, ("id",), ()),
    "partner.send": (PartnerService.send, ("topicId", "text", "requestId"), ("outingReadId",)),
    "partner.run": (PartnerService.run, ("id",), ()),
    "partner.cancel": (PartnerService.cancel, ("id",), ()),
}


def register(registry: MethodRegistry):
    service = None

    def handler(function, required, optional):
        def invoke(params):
            nonlocal service
            if set(required) - params.keys() or params.keys() - set(required + optional):
                raise ProtocolError("INVALID_PARAMS", "虚拟伙伴请求字段不正确。")
            try:
                if service is None:
                    directory = Path(os.environ.get("OPENDESK_MODULE_DATA_DIR", ""))
                    if not directory.is_absolute():
                        raise ProtocolError("DATA_DIRECTORY", "宿主未提供虚拟伙伴数据目录。")
                    connection = Connection(directory)
                    service = PartnerService(PartnerStore(directory), connection)
                    atexit.register(service.close)
                return MethodResult(function(service, params))
            except (ProviderError, StoreError) as exc:
                raise ProtocolError(exc.code, str(exc)) from None
            except (OSError, sqlite3.Error):
                raise ProtocolError("PARTNER_STORAGE", "无法访问伙伴数据，请检查本地存储后重试。") from None
        return invoke

    for name, (function, required, optional) in METHODS.items():
        registry.register(name, handler(function, required, optional))
