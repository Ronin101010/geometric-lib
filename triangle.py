def area(a, b, c):
    p = perimeter(a, b, c) / 2
    return (p*(p-a)*(p-b)*(p-c))**0.5


def perimeter(a, b, c):
    return a+b+c

import unittest

class TriangleTestCase(unittest.TestCase):
    def test_zero(self):
       res = area(0, 0, 0)
       self.assertEqual(res, 0)

       res = perimeter(0, 0, 0)
       self.assertEqual(res, 0)
       
    def test_integer(self):
       res = area(3, 4, 5)
       self.assertEqual(res, 6)

       res = perimeter(3, 4, 5)
       self.assertEqual(res, 12)
    
    def test_rational(self):
       res = area(0.3, 0.4, 0.5)
       self.assertEqual(res, 0.059999999999999984)
       
       res = perimeter(0.3, 0.4, 0.5)
       self.assertEqual(res, 1.2)