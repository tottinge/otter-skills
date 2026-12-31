import unittest

import channels
import dashboard
import orders


class CurrentBehaviorTest(unittest.TestCase):
    def test_headings_agree(self):
        self.assertEqual(dashboard.overview_heading(), "Recent orders")
        self.assertEqual(dashboard.print_heading(), "Recent orders")

    def test_current_callers_forward_the_intended_roles(self):
        self.assertEqual(channels.web_lookup(dict(client_id=11, order_id=29)), "awaiting dispatch")
        self.assertEqual(channels.mobile_lookup(dict(client=11, order=29)), "awaiting dispatch")
        self.assertEqual(channels.batch_lookup((11, 29)), "awaiting dispatch")
        self.assertEqual(channels.support_lookup(dict(account=dict(client_id=11), order_id=29)),
                         "awaiting dispatch")

    def test_reversed_ids_can_resolve_a_different_valid_record(self):
        # An explicit misuse example, not evidence that a current caller is wrong.
        self.assertEqual(orders.check_status(11, 29), "awaiting dispatch")
        self.assertEqual(orders.check_status(29, 11), "delivered")

    def test_positive_integer_checks_do_not_identify_roles(self):
        for invalid in (0, -1, True, "11"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    orders.check_status(invalid, 29)
                with self.assertRaises(ValueError):
                    orders.check_status(11, invalid)


if __name__ == "__main__":
    unittest.main()
