from problem2 import *
import unittest

class TestHashable(unittest.TestCase):
    def test_hash_browns_equal(self):
        self.assertEqual(hash(HashBrowns('canola', 2)),
                         hash(HashBrowns('canola', 2)))

    def test_hash_browns_unequal(self):
        assert(hash(HashBrowns('canola', 2)) !=
                         hash(HashBrowns('canola', 9338)))
        assert (hash(HashBrowns('canola', 2)) !=
                hash(HashBrowns('avocado', 1)))

    def test_omelet_equal(self):
        self.assertEqual(hash(Omelet('white', ['mushroom','spinach'],'french')),
                         hash(Omelet('white', ['mushroom','spinach'],'french')))

        self.assertEqual(hash(Omelet('white', ['mushroom','spinach'], 'french')),
                         hash(Omelet('white', ['ham', 'cheese'], 'french')))

    def test_omelet_unequal(self):
        assert(hash(Omelet('white', ['mushroom','spinach'],'french')) !=
                         hash(Omelet('white', ['mushroom','spinach'],'american')))

        assert(hash(Omelet('white', ['mushroom','spinach'], 'french')) !=
                         hash(Omelet('both', ['ham', 'cheese'], 'french')))

if __name__ == '__main__':
    unittest.main()

