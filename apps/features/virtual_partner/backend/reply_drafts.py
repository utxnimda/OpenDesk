"""Runs model jobs for local replies to user-supplied comments."""
import threading

from .provider import ProviderError
from .records import StoreError, _checked, _key
from .thinking import draft_comment


class ReplyDrafts:
    def __init__(self, outings, connection):
        self.outings, self.connection = outings, connection
        self.stop = threading.Event()
        self.thread = None
        self.storage_error = None
        self.lock = threading.RLock()

    def _check_storage(self):
        if self.storage_error:
            raise StoreError("REPLY_STORAGE", self.storage_error)

    def notes(self, read_id):
        with self.lock:
            self._check_storage()
            return self.outings.reply_notes(read_id)

    def begin(self, read_id, identity, incoming):
        read_id, identity = _key(read_id), _key(identity)
        incoming = _checked(incoming, 800, "对方评论")
        with self.lock:
            self._check_storage()
            if self.stop.is_set():
                raise StoreError("OUTING_MISSING", "这条外出见闻不存在或已忘记。")
            busy = self.thread is not None and self.thread.is_alive()
            with self.outings.reserve_reply(read_id, identity, incoming, busy=busy) as (reply_id, source):
                if source is None:
                    return {"id": reply_id}
                target = self.connection.draft_target()
                if not target:
                    raise StoreError("CONNECTION_REQUIRED", "请先连接用于拟回复的模型。")
            personality, video = source
            self.thread = threading.Thread(target=self._draft, args=(identity, target, personality, video, incoming),
                                           daemon=True)
            try:
                self.thread.start()
            except RuntimeError:
                self.outings.finish_reply(identity, "failed", "未能启动拟稿。")
            return {"id": identity}

    def _draft(self, identity, target, personality, video, incoming):
        try:
            draft = draft_comment(self.connection, target, personality, video, self.stop, incoming=incoming)
            status, note = ("draft", "") if draft else ("skipped", "伙伴决定略过这条评论。")
        except (ProviderError, StoreError) as exc:
            status, note, draft = "failed", str(exc), ""
        except Exception:
            status, note, draft = "failed", "拟稿失败，请检查模型连接。", ""
        with self.lock:
            if not self.stop.is_set():
                try:
                    self.outings.finish_reply(identity, status, note, draft)
                except StoreError as exc:
                    self.storage_error = str(exc)

    def close(self):
        with self.lock:
            self.stop.set()
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=0.5)
