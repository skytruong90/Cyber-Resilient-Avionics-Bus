import unittest
from bus import packet,sign,Validator
class Tests(unittest.TestCase):
    def test_valid(self): self.assertTrue(Validator().validate(packet('air_data',0,'airspeed',100,0)))
    def test_replay(self):
        v=Validator(); p=packet('air_data',0,'airspeed',100,0); self.assertTrue(v.validate(p)); self.assertFalse(v.validate(p))
    def test_tamper(self):
        p=packet('power',0,'voltage',28,0); p['frame']['value']=0; self.assertFalse(Validator().validate(p))
if __name__=='__main__': unittest.main()
