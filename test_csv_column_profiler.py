import unittest
from csv_column_profiler import profile_rows
class T(unittest.TestCase):
    def test_profile(self):
        p=profile_rows([{"a":"1","b":"x"},{"a":"3","b":""}])
        self.assertEqual(p["a"]["mean"],2.0); self.assertEqual(p["b"]["missing"],1)
    def test_empty(self): self.assertEqual(profile_rows([]),{})
if __name__=="__main__": unittest.main()
