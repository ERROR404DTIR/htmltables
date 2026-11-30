import unittest
from main import process
class Tests(unittest.TestCase):
 def test_extract(self): self.assertEqual(process('<table><tr><td>x</td></tr></table>')[0]['rows'],1)
if __name__=='__main__': unittest.main()
