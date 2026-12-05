"""Execute one Bilibili outing at a time and preserve its read receipt across shutdown."""
from __future__ import annotations

from dataclasses import dataclass, field
import threading

from . import bilibili
from .followups import matches_keyword
from .provider import ProviderError
from .records import StoreError, _tokens, contains_keyword
from .thinking import decide_followup, reflect_on_read


def listing_text(video):
    return " ".join((video["title"], video["description"], video["author"]))


def choose_video(candidates, interests, personality):
    """Explicit interests constrain the outing. With none, personality may guide exploration."""
    persona_words = {key for key, weight in _tokens(personality).items() if weight >= 3 and not key.startswith("#")}
    ranked = []
    for video in candidates:
        text = listing_text(video)
        matches = [interest for interest in interests if contains_keyword(interest, text)]
        if interests and not matches:
            continue
        affinity = sorted(persona_words & _tokens(text).keys())
        if matches:
            reason = "符合我的兴趣：" + "、".join(matches)
        elif affinity:
            reason = "角色设定里提到了「" + affinity[0] + "」，这条内容也提到了它。"
        else:
            reason = "从热门里挑了一条还没读过的内容。"
        ranked.append(((len(matches), len(affinity)), video["bvid"], reason))
    if ranked:
        _, bvid, reason = max(ranked, key=lambda row: row[0])
        return bvid, reason
    return None


@dataclass
class ActiveOuting:
    id: str
    bvid: str | None = None
    stop: threading.Event = field(default_factory=threading.Event)
    thread: threading.Thread | None = None


class OutingActivity:
    def __init__(self, outings, connection, lock):
        self.outings = outings
        self.connection = connection
        self.lock = lock
        self._active: ActiveOuting | None = None
        self._outing_store_error = None

    @property
    def busy(self):
        with self.lock:
            return self._active is not None

    def state(self):
        with self.lock:
            self._check_outing_storage()
            return self.outings.state()

    def run(self, identity):
        with self.lock:
            self._check_outing_storage()
            return self.outings.run(identity)

    def _check_outing_storage(self):
        if self._outing_store_error:
            raise StoreError("OUTING_STORAGE", self._outing_store_error)

    def start(self, identity, bvid=None):
        with self.lock:
            self._check_outing_storage()
            latest = self.outings.followup() if bvid is None else None
            pending = latest if latest and latest["status"] == "pending" else None
            settings = self.outings.begin(identity, bvid)
            if settings is not None:
                job = ActiveOuting(identity, bvid)
                self._active = job
                try:
                    # Snapshot the selected API locally. A concurrent switch is detected in Connection.reply.
                    try:
                        target, config_error = self.connection.draft_target(), ""
                    except (ProviderError, OSError):
                        target, config_error = None, "无法读取模型连接，本次未生成草稿。"
                    job.thread = threading.Thread(target=self._roam, args=(job, *settings, target, config_error, pending),
                                                  daemon=True)
                    job.thread.start()
                except RuntimeError:
                    self._active = None
                    self.outings.finish(identity, "failed", "无法开始外出，请稍后重试。")
            return identity

    def _same_pending(self, pending):
        current = self.outings.followup()
        return current is not None and current["sourceId"] == pending["sourceId"] and current["status"] == "pending"

    def _can_follow(self, job, pending):
        if self._active is not job or job.stop.is_set():
            return False
        if self._same_pending(pending):
            return True
        self.outings.finish(job.id, "skipped", "原来的待查问题已结束，这次没有继续查找。")
        return False

    def _check_target(self, target):
        if self.connection.draft_target() != target:
            raise ProviderError("CONNECTION_CHANGED", "本次外出期间模型连接已更换，已丢弃旧模型的决定。")

    def _followup_choice(self, job, pending, candidates, interests, target, config_error):
        with self.lock:
            if not self._can_follow(job, pending):
                return None
            matches = [item for item in self.outings.unseen(candidates)
                       if matches_keyword(pending["keyword"], item)
                       and (not interests or any(contains_keyword(term, listing_text(item)) for term in interests))]
            if not matches:
                self.outings.finish(job.id, "skipped", "公开热门里没有与待查问题匹配的新内容，留到下次。")
                return None
            if config_error or target is None:
                note = "模型连接无法读取" if config_error else "未配置可用模型"
                self.outings.finish(job.id, "failed" if config_error else "skipped", note + "，待查问题保留。")
                return None
            self._check_target(target)
        action, bvid = decide_followup(self.connection, target, pending, matches, job.stop)
        with self.lock:
            if not self._can_follow(job, pending):
                return None
            self._check_target(target)
            if action == "continue":
                return bvid, "从公开候选中选出了一条资料，读取其实际详情。"
            if action == "abandon":
                self.outings.abandon_followup(pending["sourceId"])
                self.outings.finish(job.id, "skipped", "这次决定放下先前的待查问题。")
            else:
                self.outings.finish(job.id, "skipped", "这次决定暂缓，待查问题保留。")
            return None

    def _finish_reflection(self, job, video, personality, target, config_error):
        followup, draft = None, ""
        if not video["description"]:
            discussion, note = "skipped", "只有标题和作者，没有足够信息拟讨论草稿。"
        elif config_error:
            discussion, note = "failed", config_error
        elif target is None:
            discussion, note = "skipped", "未配置可用模型，本次只读了公开资料。"
        else:
            draft, followup = reflect_on_read(self.connection, target, personality, video, job.stop)
            discussion = "draft" if draft else "skipped"
            note = "已拟一条本地讨论草稿。" if draft else "读过简介后，这次没有想补充的话。"
        with self.lock:
            if self._active is job and not job.stop.is_set():
                if video["description"] and target is not None and not config_error:
                    self._check_target(target)
                if followup:
                    current = self.outings.followup()
                    if current and current["status"] == "pending":
                        followup = None
                    else:
                        note += "留了一个下次想查的问题。"
                self.outings.finish(job.id, "completed", note, discussion, draft, followup=followup)

    def _select_video(self, job, persona, interests, target, config_error, pending):
        if job.bvid is not None:
            return job.bvid, "用户指定了这条视频。"
        candidates = bilibili.discover_videos()
        if pending:
            return self._followup_choice(job, pending, candidates, interests, target, config_error)
        with self.lock:
            if self._active is not job or job.stop.is_set():
                return None
            choice = choose_video(self.outings.unseen(candidates), interests, persona["personality"])
            if choice is None:
                self.outings.finish(job.id, "skipped", "这次的热门候选里没有符合条件的新内容。")
            return choice

    def _roam(self, job, persona, interests, target, config_error, pending):
        log = self.outings
        read_saved = False
        try:
            with self.lock:
                if self._active is not job or job.stop.is_set() or (pending and not self._can_follow(job, pending)):
                    return
            choice = self._select_video(job, persona, interests, target, config_error, pending)
            if choice is None:
                return
            bvid, reason = choice
            video = bilibili.read_video(bvid)
            with self.lock:
                if self._active is not job or job.stop.is_set():
                    return
                if pending:
                    source_id = None
                    note = "已读取公开详情。原来的待查问题已经结束。"
                    if self._same_pending(pending):
                        try:
                            self._check_target(target)
                        except (OSError, ProviderError):
                            note = "已读到实际详情。原先的模型连接已更换或不可用，待查问题保留。"
                        else:
                            source_id = pending["sourceId"]
                            note = "已读到实际详情，内容与关键词不符，待查问题保留。"
                    log.record_read(job.id, video, reason, followup_source=source_id)
                    read_saved = True
                    if source_id:
                        current = log.followup()
                        if current and current["resultId"] == job.id:
                            note = "读到了与待查问题相关的新资料。"
                    log.finish(job.id, "completed", note, "skipped")
                    return
                log.record_read(job.id, video, reason)
                read_saved = True
            self._finish_reflection(job, video, persona["personality"], target, config_error)
        except Exception as exc:
            with self.lock:
                if self._active is not job or job.stop.is_set():
                    return
                known_error = isinstance(exc, (bilibili.BilibiliError, ProviderError, StoreError))
                note = str(exc) if known_error else ("生成讨论草稿失败，请检查模型连接。" if read_saved
                                                      else "未能完成外出，请检查网络或本地存储。")
                try:
                    if pending and self._same_pending(pending):
                        note += " 待查问题保留。"
                    if read_saved:
                        log.finish(job.id, "completed", note, "failed")
                    else:
                        log.finish(job.id, "failed", note)
                except StoreError as storage_error:
                    self._outing_store_error = str(storage_error)
        finally:
            with self.lock:
                if self._active is job:
                    self._active = None

    def request_stop(self):
        with self.lock:
            job = self._active
            if job:
                job.stop.set()
            return job

    def finish_stop(self, job):
        if job:
            if job.thread and job.thread.is_alive():
                job.thread.join(timeout=0.5)
            self.outings.interrupt()
