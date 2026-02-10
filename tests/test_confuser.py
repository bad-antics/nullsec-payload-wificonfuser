import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_wificonfuser.core import SSIDGenerator

class TestSSID(unittest.TestCase):
    def test_random(self):
        g=SSIDGenerator()
        r=g.generate_random(10)
        self.assertEqual(len(r),10)
    def test_themed(self):
        g=SSIDGenerator()
        r=g.generate_themed("business",5)
        self.assertEqual(len(r),5)
    def test_similar(self):
        g=SSIDGenerator()
        r=g.generate_similar("HomeNetwork",3)
        self.assertEqual(len(r),3)

if __name__=="__main__": unittest.main()
