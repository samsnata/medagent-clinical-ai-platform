import unittest
from src.core import Study,assess,Triage
class Tests(unittest.TestCase):
    def test_safety_gate(self):
        self.assertEqual(assess("prescribe dose",()).status,Triage.ESCALATE)
    def test_only_reviewed_studies(self):
        r=assess("diabetes research",(Study("a","diabetes","x",False),Study("b","diabetes","x",True)))
        self.assertEqual(r.sources,("b",))
if __name__=="__main__": unittest.main()
