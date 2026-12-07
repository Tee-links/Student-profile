import unittest
from Myprogram import add 

class TestProgram (unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(8, 10), 18)
