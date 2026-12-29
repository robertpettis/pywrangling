import unittest

import pandas as pd

from pywrangling.wrangling_functions import proper_case


class ProperCaseTests(unittest.TestCase):
    def test_defaults_keep_capitalizing_each_word(self):
        df = pd.DataFrame({"name": ["  JASON'S HAT AND THE DA ", None, ""]})
        self.assertIs(proper_case(df, "name"), df)
        self.assertEqual(df.loc[0, "name"], "Jason's Hat And The Da")
        self.assertTrue(pd.isna(df.loc[1, "name"]))
        self.assertEqual(df.loc[2, "name"], "")

    def test_lowercase_only_interior_small_words(self):
        df = pd.DataFrame({"title": ["THE CAT IN THE HAT", "A PLACE TO BE", "AND"]})
        proper_case(df, "title", lowercase_small_words=True)
        self.assertEqual(df["title"].tolist(), ["The Cat in the Hat", "A Place to Be", "And"])

    def test_exceptions_match_whole_words_and_preserve_punctuation(self):
        df = pd.DataFrame({"name": ["da IN DALLAS, ADA AND (sLeD).", "SLEDDING", None]})
        exceptions = {"DA": "DA", "sled": "SLED"}
        proper_case(df, "name", exceptions=exceptions)
        self.assertEqual(df.loc[0, "name"], "DA In Dallas, Ada And (SLED).")
        self.assertEqual(df.loc[1, "name"], "Sledding")
        self.assertTrue(pd.isna(df.loc[2, "name"]))
        self.assertEqual(exceptions, {"DA": "DA", "sled": "SLED"})

    def test_explicit_spelling_overrides_small_words(self):
        df = pd.DataFrame({"title": ["NOTES ON IT AND AS IN DALLAS"]})
        proper_case(df, "title", lowercase_small_words=True, exceptions={"as": "AS", "it": "IT"})
        self.assertEqual(df.loc[0, "title"], "Notes on IT and AS in Dallas")
