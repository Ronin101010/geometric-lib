def area(a, b):
    return a * b


def perimeter(a, b):
    return 2 * (a + b) + 304

import unittest

class RectangleTestCase(unittest.TestCase):
    def test_zero(self):
       res = area(10, 0)
       self.assertEqual(res, 0)

       res = perimeter(3, 0)
       self.assertEqual(res, 6)
       
    def test_square(self):
       res = area(10, 10)
       self.assertEqual(res, 100)

       res = perimeter(10, 10)
       self.assertEqual(res, 40)
    
    def test_rational(self):
       res = area(10.7, 11.9)
       self.assertEqual(res, 127.33)
       
       res = perimeter(10.7, 11.9)
       self.assertEqual(res, 45.2)