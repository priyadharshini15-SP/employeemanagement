import unittest

from employee import *

class TestEmployee(unittest.TestCase):

    def test_add_employee(self):

        employees.clear()

        add_employee(101,"Rahul","HR")

        self.assertEqual(get_employee_count(),1)

    def test_multiple_employee(self):

        employees.clear()

        add_employee(101,"Rahul","HR")

        add_employee(102,"Priya","IT")

        self.assertEqual(get_employee_count(),2)

if __name__=="__main__":
    unittest.main()