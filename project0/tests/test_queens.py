# test_queens.py
#
# ICS 33 Winter 2025
# Project 0: History of Modern
#
# Unit tests for the QueensState class in "queens.py".
#
# Docstrings are not required in your unit tests, though each test does need to have
# a name that clearly indicates its purpose.  Notice, for example, that the provided
# test method is named "test_queen_count_is_zero_initially" instead of something generic
# like "test_queen_count", since it doesn't entirely test the "queen_count" method,
# but instead focuses on just one aspect of how it behaves.  You'll want to do likewise.
import queens
from queens import QueensState
import unittest



class TestQueensState(unittest.TestCase):
    def test_queen_count_is_zero_initially(self):
        state = QueensState(8, 8)
        self.assertEqual(state.queen_count(), 0)

    def test_queens_is_empty_initially(self):
        state = QueensState(8, 8)
        self.assertEqual(state.queens(), [])

    def test_can_add_and_check_positions(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(0,0), queens.Position(7,7)])
        self.assertTrue(new_state.has_queen(queens.Position(0,0)))
        self.assertTrue(new_state.has_queen(queens.Position(7,7)))
        self.assertFalse(new_state.has_queen(queens.Position(4,4)))

    def test_raises_error_when_duplicate_queen_contained(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 7)])
        try:
            new_new_state = new_state.with_queens_added([queens.Position(0,0)])
            raise AssertionError("Duplicate should not have been added")
        except queens.DuplicateQueenError:
            pass

    def test_can_remove_positions(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 7)])
        self.assertTrue(new_state.has_queen(queens.Position(0, 0)))
        new_new_state = new_state.with_queens_removed([queens.Position(0, 0)])
        self.assertFalse(new_new_state.has_queen(queens.Position(0, 0)))

    def tests_raises_error_when_missing_queen_to_be_removed(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 7)])
        try:
            new_new_state = new_state.with_queens_removed([queens.Position(0, 2)])
            raise AssertionError("Duplicate should not have been added")
        except queens.MissingQueenError:
            pass

    def tests_adding_new_queen_increases_queen_count(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 7)])
        self.assertEqual(state.queen_count(), 0)
        self.assertEqual(new_state.queen_count(), 2)

    def tests_removing_queen_decreases_queen_count(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 7)])
        new_new_state = new_state.with_queens_removed([queens.Position(0, 0)])
        self.assertEqual(state.queen_count(), 0)
        self.assertEqual(new_state.queen_count(), 2)
        self.assertEqual(new_new_state.queen_count(), 1)

    def tests_queens_unsafe_horizontally(self):
        state = QueensState(8, 8)
        self.assertFalse(state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(0, 7)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(2, 3), queens.Position(2, 4)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(2, 3), queens.Position(3, 5)])
        self.assertFalse(new_state.any_queens_unsafe())

    def test_queens_unsafe_vertically(self):
        state = QueensState(8, 8)
        self.assertFalse(state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 0)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(3, 2), queens.Position(4, 2)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(1, 3), queens.Position(2, 5)])
        self.assertFalse(new_state.any_queens_unsafe())

    def test_queens_unsafe_left_to_right_diagonally(self):
        state = QueensState(8, 8)
        self.assertFalse(state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(0, 0), queens.Position(7, 7)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(3, 2), queens.Position(4, 3)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(2, 3), queens.Position(6, 4)])
        self.assertFalse(new_state.any_queens_unsafe())

    def test_queens_unsafe_right_to_left_diagonally(self):
        state = QueensState(8, 8)
        self.assertFalse(state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(7, 0), queens.Position(0, 7)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(5, 2), queens.Position(4, 1)])
        self.assertTrue(new_state.any_queens_unsafe())
        new_state = state.with_queens_added([queens.Position(4, 2), queens.Position(1, 3)])
        self.assertFalse(new_state.any_queens_unsafe())

    def test_str_methods_duplicate_error(self):
        err = queens.DuplicateQueenError(queens.Position(0,0))
        self.assertEqual(str(err),f'duplicate queen in row 0 column 0')

    def test_str_methods_missing_error(self):
        err = queens.MissingQueenError(queens.Position(0, 0))
        self.assertEqual(str(err),f'missing queen in row 0 column 0')

    def test_positions_out_of_bounds_not_added(self):
        state = QueensState(8, 8)
        new_state = state.with_queens_added([queens.Position(9, 9)])
        self.assertEqual(new_state.queen_count(), 0)
        new_state = state.with_queens_added([queens.Position(8, 8)])
        self.assertEqual(new_state.queen_count(), 0)


if __name__ == '__main__':
    unittest.main()
