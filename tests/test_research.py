import unittest
from unittest.mock import patch
from alex_karales_capstone.research import public_url, research
from alex_karales_capstone.models import example_inputs

class ResearchTests(unittest.TestCase):
    def test_private(self):
        for url in ['http://127.0.0.1','http://169.254.169.254','http://[::1]','file:///etc/passwd','https://user:pass@example.com','https://example.com:8080']:
            with self.subTest(url=url), self.assertRaises(ValueError): public_url(url)
    @patch('alex_karales_capstone.research.socket.getaddrinfo',return_value=[(2,1,6,'',('8.8.8.8',443))])
    def test_public(self,mock): self.assertEqual(public_url('https://example.com'),'https://example.com')
    @patch('alex_karales_capstone.research.fetch',side_effect=ValueError('blocked'))
    @patch('alex_karales_capstone.research.search',return_value=[{'href':'https://example.net','body':'unverified snippet'}])
    def test_no_snippet_evidence(self,search,fetch):
        result=research(example_inputs()); self.assertEqual(result['sources'],[]); self.assertTrue(result['errors'])
    @patch('alex_karales_capstone.research.fetch',side_effect=lambda u,k:{'url':u,'title':'Example','text':'Actual page text','retrieved_at':'test'})
    @patch('alex_karales_capstone.research.search',return_value=[{'href':'https://example.net'}])
    def test_registry(self,search,fetch):
        result=research(example_inputs()); self.assertEqual(len(result['sources']),3); self.assertEqual([s['id'] for s in result['sources']],['S1','S2','S3'])
