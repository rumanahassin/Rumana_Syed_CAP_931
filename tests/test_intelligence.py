import unittest
from alex_karales_capstone.intelligence import validate,parse,extract_upload
class IntelligenceTests(unittest.TestCase):
    def test_valid(self):
        q='Exact evidence from source.'; r=dict(claim='Claim',quote=q,source_id='S1',kind='fact'); self.assertEqual(len(validate([r],[dict(id='S1',text=q)])[0]),1)
    def test_fake(self):
        self.assertEqual(len(validate([dict(claim='Claim',quote='Invented quotation',source_id='S1',kind='fact')],[dict(id='S1',text='Actual source')])[1]),1)
    def test_parse(self): self.assertEqual(parse('{"findings":[]}'),[])
    def test_upload(self): self.assertEqual(extract_upload('a.txt',b'Product overview'),'Product overview')
    def test_bad_upload(self):
        with self.assertRaises(ValueError): extract_upload('a.exe',b'bad')
