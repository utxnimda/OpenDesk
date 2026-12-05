import os
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from apps.features.virtual_partner.backend.provider import Connection, ProviderError
from test_provider import Vault


class SharedConnectionTests(unittest.TestCase):
    def test_switch_reopen_and_reject_draft_reserved_before_switch(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, OPENDESK_AI_CONFIG_DIR=tmp), \
                patch('apps.features.virtual_partner.backend.provider.SharedAI') as shared_class:
            folder = Path(tmp) / 'partner'
            vault = Vault()
            local = Connection(folder, vault=vault)
            local.save('https://example.invalid/v1', 'personal-model', 'personal-key')
            before = local.draft_target()
            shared = shared_class.return_value
            shared.public.return_value = {'provider': 'cursor', 'configured': True, 'model': ''}
            shared.target.return_value = ('cursor', 'revision')
            self.assertEqual(local.select_source('shared')['model'], 'Cursor ACP')
            restored = Connection(folder, vault=vault)
            self.assertTrue(restored.public()['ready'])
            history = [{'role': 'user', 'text': '小船叫什么？'}]
            stop = threading.Event()
            delta = lambda _: None
            with self.assertRaisesRegex(ProviderError, '连接已更换'):
                restored.reply('人格', [], history, delta, stop, expected_target=before)
            shared.reply.assert_not_called()
            target = restored.draft_target()
            restored.reply('人格', ['纸船'], history, delta, stop, expected_target=target)
            messages = shared.reply.call_args.args[0]
            self.assertIn('人格', messages[0]['content'])
            self.assertIn('纸船', messages[1]['content'])
            self.assertEqual(messages[2], {'role': 'user', 'content': '小船叫什么？'})
            self.assertNotIn('personal-key', str(shared.reply.call_args))
            self.assertEqual(shared.reply.call_args.kwargs['expected_target'], ('cursor', 'revision'))
            self.assertEqual(restored.select_source('private')['model'], 'personal-model')
            with self.assertRaisesRegex(ProviderError, '连接已更换'):
                restored.reply('人格', [], history, delta, stop, expected_target=target)
