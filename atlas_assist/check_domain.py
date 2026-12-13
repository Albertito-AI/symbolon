import unittest
from copy import deepcopy

from domain import analyse, EXAMPLE


class InvoiceTests(unittest.TestCase):
    def test_offsetting_changes(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["computed_delta_minor"], 0)
        self.assertEqual(result["changes"][0]["quantity_delta"], 1)

    def test_removed_added_and_misstated(self):
        data = deepcopy(EXAMPLE)
        data["delivery"]["items"][0].update(line_id="line-2", quantity=4)
        result = analyse(data)
        self.assertEqual([x["change"] for x in result["changes"]], ["removed", "added"])
        self.assertEqual(result["computed_delta_minor"], 1000)
        self.assertEqual(result["delivery_declared_minus_computed"], -1000)

    def test_duplicate_id_or_overflow(self):
        data = deepcopy(EXAMPLE)
        lines = data["delivery"]["items"]
        lines.append(lines[0])
        with self.assertRaises(ValueError):
            analyse(data)
        lines.pop()
        lines[0]["unit_minor"] = 2**53 - 1
        with self.assertRaises(ValueError):
            analyse(data)
