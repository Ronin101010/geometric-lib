
def area(a):
    return a * a


def perimeter(a):
    return 4 * a

import unittest

class SquareTestCase(unittest.TestCase):
    def test_zero(self):
       res = area(0)
       self.assertEqual(res, 0)

       res = perimeter(0)
       self.assertEqual(res, 0)
       
    def test_integer(self):
       res = area(10)
       self.assertEqual(res, 100)

       res = perimeter(10)
       self.assertEqual(res, 40)
    
    def test_rational(self):
       res = area(10.7)
       self.assertEqual(res, 114.48999999999998)
       
       res = perimeter(11.9)
       self.assertEqual(res, 47.6)