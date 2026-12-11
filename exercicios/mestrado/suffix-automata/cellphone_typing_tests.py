"""Testes do Cellphone Typing. Rode com: python -m unittest cellphone_typing_tests"""

import unittest

from cellphone_typing import Trie, average_keystrokes, solve


class TrieTest(unittest.TestCase):
    def test_keystrokes_per_word(self):
        tree = Trie()
        for word in ["hello", "hell", "heaven", "goodbye"]:
            tree.insert(word)
        self.assertEqual(tree.keystrokes("hello"), 3)  # h, l, o
        self.assertEqual(tree.keystrokes("hell"), 2)  # h, l
        self.assertEqual(tree.keystrokes("heaven"), 2)  # h, a
        self.assertEqual(tree.keystrokes("goodbye"), 1)  # g

    def test_first_letter_is_always_typed(self):
        # todas as palavras começam com 'h': a raiz tem um único filho
        tree = Trie()
        for word in ["hi", "he", "h"]:
            tree.insert(word)
        self.assertEqual(tree.keystrokes("h"), 1)
        self.assertEqual(tree.keystrokes("hi"), 2)
        self.assertEqual(tree.keystrokes("he"), 2)

    def test_single_word(self):
        self.assertEqual(average_keystrokes(["abc"]), 1.0)


class SampleTest(unittest.TestCase):
    """Exemplo oficial do problema UVa 12526."""

    def test_sample_input(self):
        sample = """4
hello
hell
heaven
goodbye
3
hi
he
h
7
structure
structures
ride
riders
stress
solstice
ridiculous
"""
        self.assertEqual(list(solve(sample.split())), ["2.00", "1.67", "2.71"])

    def test_empty_input(self):
        self.assertEqual(list(solve([])), [])


if __name__ == "__main__":
    unittest.main()
