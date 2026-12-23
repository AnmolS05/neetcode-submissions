from pathlib import Path
import runpy
from typing import List
import unittest


class SolutionTests(unittest.TestCase):
    def test_latest_submissions(self):
        def latest(problem):
            files = Path('Data Structures & Algorithms', problem).glob('submission-*.py')
            source = max(files, key=lambda f: int(f.stem.split('-')[-1]))
            return runpy.run_path(str(source), init_globals={'List': List})['Solution']()

        duplicates = latest('duplicate-integer')
        self.assertFalse(duplicates.hasDuplicate([]))
        self.assertTrue(duplicates.hasDuplicate([2, -1, 2]))
        self.assertTrue(latest('is-palindrome').isPalindrome('A man, a plan, a canal: Panama'))
        self.assertFalse(latest('is-anagram').isAnagram('abb', 'aab'))
        self.assertEqual(sorted(latest('two-integer-sum').twoSum([3, 3], 6)), [0, 1])
        groups = latest('anagram-groups').groupAnagrams(['abc', 'cab', 'z'])
        self.assertCountEqual([sorted(group) for group in groups], [['abc', 'cab'], ['z']])
