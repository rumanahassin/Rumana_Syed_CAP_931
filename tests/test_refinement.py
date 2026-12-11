import unittest
from alex_karales_capstone.refinement import resolve,passages
from alex_karales_capstone.intelligence import example
class RefinementTests(unittest.TestCase):
    def test_restore(self):
        p={'id':'S1.0.0','source_id':'S1','text':'Original evidence sentence.'}; r=resolve([{'passage_id':p['id'],'claim':'A claim','kind':'fact'}],{p['id']:p},'strategy'); self.assertEqual(r[0]['quote'],p['text'])
    def test_unknown(self):
        self.assertEqual(resolve([{'passage_id':'fake','claim':'A claim','kind':'fact'}],{},'strategy'),[])
    def test_alignment(self):
        p={'id':'a','source_id':'S1','text':'Original evidence sentence.'}; self.assertEqual(resolve([{'passage_id':'a','claim':'A claim','kind':'fact'}],{'a':p},'alignment'),[])
    def test_passages(self):
        s={'id':'S1','role':'leadership','title':'Biography','text':'Satya Nadella is Chairman and Chief Executive Officer of Microsoft.'}; self.assertEqual(passages([s],'leadership',example())[0]['text'],s['text'])
