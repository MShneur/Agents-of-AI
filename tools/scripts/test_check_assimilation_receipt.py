import unittest

from check_assimilation_receipt import validate


def row(identifier):
    return {
        'id': identifier,
        'baseline': 'Check success.',
        'change': 'Check a specified failure.',
        'owner': 'Verification',
        'acceptance_check': 'The failure is detected.',
    }


class ReceiptTests(unittest.TestCase):
    def test_exact_match_is_order_independent(self):
        self.assertEqual(validate(['a', 'b'], [row('b'), row('a')]), [])
        self.assertEqual(validate([], []), [])

    def test_rejects_second_row_for_one_approved_change(self):
        self.assertEqual(validate(['a'], [row('a'), row('a')]), ["Duplicate ID: 'a'"])
        self.assertEqual(validate(['a'], [row('a'), row('alias')]), ["Unexpected ID: 'alias'"])

    def test_rejects_missing_change_and_missing_evidence(self):
        incomplete = row('a')
        incomplete['acceptance_check'] = ' '
        self.assertEqual(
            validate(['a', 'b'], [incomplete]),
            ['Row 1 requires acceptance_check.', "Missing ID: 'b'"],
        )

    def test_rejects_invalid_input(self):
        for approved in ('a', ['a', 'a'], [' a'], [{}]):
            with self.subTest(approved=approved), self.assertRaises(ValueError):
                validate(approved, [])
        with self.assertRaises(ValueError):
            validate([], {'id': 'a'})
        self.assertEqual(validate([], [None]), ['Row 1 requires a nonblank id.'])
