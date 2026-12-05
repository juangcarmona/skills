"""Installation recommendations are consistent without becoming runtime policy."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('scope_validation', ROOT / 'scripts/validate.py')
validation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validation)


class InstallationMetadataTests(unittest.TestCase):
    def setUp(self):
        self.valid = {'recommended-scope': 'user', 'supported-scopes': 'user, project', 'context': 'repository', 'agent-portability': 'agnostic'}

    def test_project_context_does_not_force_project_installation(self):
        self.assertEqual(validation.installation_metadata_errors(self.valid), [])
        self.assertEqual(validation.installation_metadata_errors({**self.valid, 'recommended-scope': 'project'}), [])

    def test_recommendation_must_be_supported(self):
        self.assertTrue(validation.installation_metadata_errors({**self.valid, 'supported-scopes': 'project'}))

    def test_malformed_or_ambiguous_values_are_rejected(self):
        for change in ({'supported-scopes': 'user, user'}, {'supported-scopes': ['user']}, {'recommended-scope': True}, {'context': 'production'}, {'context': 'text, '}, {'agent-portability': 'tested-everywhere'}):
            with self.subTest(change=change):
                self.assertTrue(validation.installation_metadata_errors({**self.valid, **change}))

    def test_mixed_contexts_and_tool_specific_declarations_are_supported(self):
        self.assertEqual(validation.installation_metadata_errors({**self.valid, 'context': 'text, repository', 'agent-portability': 'tool-specific'}), [])
