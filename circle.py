import math


def area(r):
    return math.pi * r * r * r


def perimeter(r):
    return 2 * math.pi * r

import unittest

class CircleTestCase(unittest.TestCase):
    def test_zero(self):
       res = area(0)
       self.assertEqual(res, 0)

       res = perimeter(0)
       self.assertEqual(res, 0)
       
    def test_integer(self):
       res = area(10)
       self.assertEqual(res, 314.1592653589793)

       res = perimeter(10)
       self.assertEqual(res, 62.83185307179586)
    
    def test_rational(self):
       res = area(10.7)
       self.assertEqual(res, 359.68094290949534)
       
       res = perimeter(11.9)
       self.assertEqual(res, 74.76990515543707)