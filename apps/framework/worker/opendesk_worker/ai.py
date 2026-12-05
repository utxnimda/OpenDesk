"""Shared, user-selected AI connection. Only the host registers the settings writer."""
from __future__ import annotations

import os
from pathlib import Path
import re
import time
from uuid import uuid4

import opendesk_worker.ai_acp as ai_acp
from .ai_errors import AiError
from .ai_http import REPLY_TIMEOUT, _base_url, _check_active, _check_key, _model, reply_http, request_body
from .ai_storage import MISSING, config_lock, read_json, write_json
from .protocol import ProtocolError
from .registry import MethodResult
from .secrets import SecretStoreError, WindowsSecretStore


PROVIDERS = ('api', 'cursor', 'codex')
_AGENTS = ('cursor', 'codex')
_DEFAULT = {
    'schemaVersion': 1, 'revision': None, 'provider': 'api',
    'baseUrl': 'https://api.openai.com/v1', 'model': '', 'credentialRef': None,
}


def _agent_directory(value):
    if isinstance(value, str) and not value.strip():
        return ''
    if (not isinstance(value, str) or len(value) > 2048 or not value.isprintable()
            or value.startswith(('\\\\', '//')) or not Path(value).is_absolute()):
        raise AiError('INVALID_DIRECTORY', '请填写本机的绝对安装目录，或留空使用自动发现。')
    return str(Path(value))


def _acp_available(agent, directories):
    directory = directories[agent]
    return ai_acp.acp_available(agent, directory=directory) if directory else ai_acp.acp_available(agent)


class SharedAI:
    def __init__(self, directory=None, *, vault=None):
        path = Path(directory if directory is not None else os.environ.get('OPENDESK_AI_CONFIG_DIR', ''))
        if not path.is_absolute():
            raise AiError('AI_CONFIG_DIR', '宿主尚未提供通用 AI 配置目录，请使用支持此功能的 OpenDesk 版本。')
        try:
            path.mkdir(parents=True, exist_ok=True)
        except OSError:
            raise AiError('AI_CONFIG_DIR', '无法打开通用 AI 配置目录，请检查宿主数据目录权限。') from None
        self._file = path / 'settings.json'
        self._lock = path / 'settings.lock'
        self._vault = vault if vault is not None else WindowsSecretStore(path / 'credentials', 'opendesk.shared-ai')

    def _read(self):
        state = read_json(self._file, 32 * 1024)
        empty_dirs = dict.fromkeys(_AGENTS, '')
        if state is MISSING:
            return {**_DEFAULT, 'agentDirectories': empty_dirs}
        try:
            if (not isinstance(state, dict) or set(state) - {'agentDirectories'} != set(_DEFAULT)
                    or type(state['schemaVersion']) is not int or state['schemaVersion'] != 1
                    or state['provider'] not in PROVIDERS
                    or not isinstance(state['revision'], str) or not re.fullmatch('[a-f0-9]{32}', state['revision'])
                    or _base_url(state['baseUrl']) != state['baseUrl']):
                raise ValueError
            directories = state.setdefault('agentDirectories', empty_dirs)
            if (not isinstance(directories, dict) or set(directories) != set(_AGENTS)
                    or any(_agent_directory(path) != path for path in directories.values())):
                raise ValueError
            key_ref = state['credentialRef']
            if key_ref is None:
                if state['model'] != '' or state['provider'] == 'api':
                    raise ValueError
            else:
                if not isinstance(key_ref, str) or not re.fullmatch('[a-f0-9]{32}', key_ref):
                    raise ValueError
                _model(state['model'])
        except (AiError, ValueError):
            raise AiError('CONFIG_FORMAT', '通用 AI 的 settings.json 格式无效或版本不兼容，请检查原文件。') from None
        return state

    def _public(self, state):
        has_key = self._vault.has(state['credentialRef'])
        directories = state['agentDirectories']
        available = {provider: _acp_available(provider, directories) for provider in _AGENTS}
        provider = state['provider']
        return {'provider': provider, 'baseUrl': state['baseUrl'], 'model': state['model'],
                'hasKey': has_key, 'configured': has_key if provider == 'api' else available[provider],
                'available': available, 'agentDirectories': directories}

    def public(self):
        with config_lock(self._lock):
            return self._public(self._read())

    def save(self, params):
        if not isinstance(params, dict) or params.get('provider') not in PROVIDERS:
            raise AiError('INVALID_PROVIDER', '请选择 API 直连、Cursor ACP 或 Codex ACP。')
        provider = params['provider']
        required = {'provider', 'baseUrl', 'model'} if provider == 'api' else {'provider'}
        optional = {'apiKey'} if provider == 'api' else {'directory'}
        if not required <= set(params) <= required | optional:
            raise AiError('INVALID_PARAMS', '连接参数与选中的 AI 服务不匹配。')
        with config_lock(self._lock):
            state = self._read()
            old_ref = state['credentialRef']
            new_ref = None
            if provider == 'api':
                base_url, model = _base_url(params['baseUrl']), _model(params['model'])
                key = params.get('apiKey')
                _check_key(key)
                if key:
                    try:
                        new_ref = self._vault.put(key)
                    except (SecretStoreError, OSError):
                        raise AiError('KEY_UNAVAILABLE', 'Windows 无法保护此 API Key，请检查凭据环境。') from None
                elif base_url != state['baseUrl'] or not self._vault.has(old_ref):
                    raise AiError('KEY_REQUIRED', '请为此 API 地址输入 Key。')
                state.update(baseUrl=base_url, model=model, credentialRef=new_ref or old_ref)
            elif 'directory' in params:
                state['agentDirectories'][provider] = _agent_directory(params['directory'])
            state.update(provider=provider, revision=uuid4().hex)
            try:
                write_json(self._file, state)
            except AiError:
                if new_ref:
                    self._vault.delete(new_ref)
                raise
            if old_ref and new_ref:
                try:
                    self._vault.delete(old_ref)
                except (OSError, SecretStoreError):
                    raise AiError('KEY_CLEANUP', '新设置已保存，请检查数据目录中旧凭据的清理状态。') from None
            return self._public(state)

    @staticmethod
    def _target(state):
        return (state['provider'], state['revision'])

    def target(self):
        with config_lock(self._lock):
            state = self._read()
            ready = (self._vault.has(state['credentialRef']) if state['provider'] == 'api'
                     else _acp_available(state['provider'], state['agentDirectories']))
            return self._target(state) if ready else None

    def reply(self, messages, on_delta, cancelled, *, expected_target=None):
        deadline = time.monotonic() + REPLY_TIMEOUT
        _check_active(cancelled, deadline)
        with config_lock(self._lock):
            state = self._read()
            if expected_target is not None and expected_target != self._target(state):
                raise AiError('CONNECTION_CHANGED', '通用 AI 连接已变更，请重新发起本次请求。')
            body = request_body(state['model'], messages)
            if state['provider'] == 'api':
                if not self._vault.has(state['credentialRef']):
                    raise AiError('KEY_REQUIRED', '请先在 OpenDesk 的通用 AI 设置中保存 API Key。')
                try:
                    key = self._vault.get(state['credentialRef'])
                    _check_key(key)
                    if not key:
                        raise ValueError
                except (SecretStoreError, OSError, AiError, ValueError):
                    raise AiError('KEY_UNAVAILABLE', '无法读取通用 AI 的 Key，请重新保存。') from None
        if state['provider'] == 'api':
            return reply_http(state['baseUrl'], key, body, on_delta, cancelled, deadline)
        directory = state['agentDirectories'][state['provider']]
        if directory:
            return ai_acp.reply_acp(state['provider'], messages, on_delta, cancelled, directory=directory)
        return ai_acp.reply_acp(state['provider'], messages, on_delta, cancelled)


def register_ai_settings(registry):
    def handler(params, *, save):
        try:
            if not save and params:
                raise AiError('INVALID_PARAMS', '读取通用 AI 设置无需参数。')
            ai = SharedAI()
            return MethodResult(ai.save(params) if save else ai.public())
        except AiError as error:
            raise ProtocolError(error.code, error.message) from None

    registry.register('ai.settings.get', lambda params: handler(params, save=False))
    registry.register('ai.settings.save', lambda params: handler(params, save=True))
