import unittest
import printing
import contextlib
import io

class TestPrinting(unittest.TestCase):
    def test_printing_values_in_range_with_one_step(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            printing.print_values_in_range(0,5,1)
        self.assertEqual(output.getvalue(), '0\n1\n2\n3\n4\n')

    def test_printing_values_in_range_with_multiple_ranges_and_steps(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            printing.print_values_in_range(2,9,3)
        self.assertEqual(output.getvalue(), '2\n5\n8\n')
        with contextlib.redirect_stdout(io.StringIO()) as output:
            printing.print_values_in_range(3,7,2)
        self.assertEqual(output.getvalue(), '3\n5\n')
        with contextlib.redirect_stdout(io.StringIO()) as output:
            printing.print_values_in_range(-1,2,2)
        self.assertEqual(output.getvalue(), '-1\n1\n')

    def test_reversing_list(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            printing.print_reversed_list([[1,2,3],['b','c'],[3,4,5]])
        self.assertEqual(output.getvalue(), '[3, 2, 1]\n[\'c\', \'b\']\n[5, 4, 3]\n')

if __name__ == '__main__':
    unittest.main()
