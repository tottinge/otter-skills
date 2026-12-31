import unittest

import design_a
import design_b
import design_c


DESIGNS = (design_a, design_b, design_c)


class BoundaryBehaviorTest(unittest.TestCase):
    def test_valid_inputs_keep_the_same_results(self):
        for design in DESIGNS:
            for timestamp in (0, 1700000000):
                payload = dict(client_id=11, order_id=29, timestamp=timestamp)
                with self.subTest(design=design.__name__, timestamp=timestamp):
                    self.assertEqual(design.lookup(payload), ("status", 11, 29, timestamp))
                    self.assertEqual(design.cancel(payload), ("cancel", 11, 29, timestamp))

    def test_invalid_inputs_keep_the_same_rejections(self):
        for design in DESIGNS:
            for operation in (design.lookup, design.cancel):
                for field, invalid_values in (
                    ("client_id", (0, -1, True, "11")),
                    ("order_id", (0, -1, False, "29")),
                    ("timestamp", (-1, True, "0")),
                ):
                    for value in invalid_values:
                        payload = dict(client_id=11, order_id=29, timestamp=0)
                        payload[field] = value
                        with self.subTest(design=design.__name__, field=field, value=value):
                            with self.assertRaises(ValueError):
                                operation(payload)

    def test_missing_fields_are_reported_before_invalid_present_values(self):
        for design in DESIGNS:
            for operation in (design.lookup, design.cancel):
                for payload, missing_field in (
                    ({}, "client_id"),
                    ({"client_id": 0}, "order_id"),
                    ({"client_id": 0, "order_id": -1}, "timestamp"),
                ):
                    with self.subTest(design=design.__name__, operation=operation.__name__,
                                      payload=payload):
                        with self.assertRaises(KeyError) as raised:
                            operation(payload)
                        self.assertEqual(raised.exception.args, (missing_field,))

    def test_complete_payloads_keep_validation_precedence_and_messages(self):
        for design in DESIGNS:
            for operation in (design.lookup, design.cancel):
                for payload, message in (
                    ({"client_id": 0, "order_id": 0, "timestamp": -1}, "invalid client ID"),
                    ({"client_id": 11, "order_id": 0, "timestamp": -1}, "invalid order ID"),
                    ({"client_id": 11, "order_id": 29, "timestamp": -1}, "invalid timestamp"),
                ):
                    with self.subTest(design=design.__name__, operation=operation.__name__,
                                      payload=payload):
                        with self.assertRaises(ValueError) as raised:
                            operation(payload)
                        self.assertEqual(str(raised.exception), message)

    def test_a_accepts_swapped_internal_roles(self):
        self.assertEqual(design_a.check_status(29, 11, 0), ("status", 29, 11, 0))

    def test_b_accepts_swapped_internal_roles(self):
        request = design_b.Request(29, 11, 0)
        self.assertEqual(design_b.check_status(request), ("status", 29, 11, 0))

    def test_c_rejects_swapped_typed_roles_at_construction(self):
        with self.assertRaises(TypeError):
            design_c.Request(design_c.OrderId(29), design_c.ClientId(11), design_c.Timestamp(0))

    def test_c_rejects_primitive_internal_roles(self):
        with self.assertRaises(TypeError):
            design_c.Request(11, 29, 0)

    def test_c_does_not_establish_relationship_or_payload_provenance(self):
        # These IDs might not belong together. All designs accept them, and all
        # accept raw payload values swapped before domain values are constructed.
        payload = dict(client_id=29, order_id=11, timestamp=0)
        for design in DESIGNS:
            self.assertEqual(design.lookup(payload), ("status", 29, 11, 0))


if __name__ == "__main__":
    unittest.main()
