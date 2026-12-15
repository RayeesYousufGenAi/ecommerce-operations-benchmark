import unittest

from ecom_ops.reconcile import reconcile_orders_and_payments


class TestEcomOps(unittest.TestCase):
    def test_detects_missing_and_mismatched_payments(self):
        orders = [
            {"order_id": "O1", "total": 100.0},
            {"order_id": "O2", "total": 50.0},
            {"order_id": "O3", "total": 75.0},
        ]
        payments = [
            {"order_id": "O1", "amount": 100.0},
            {"order_id": "O2", "amount": 40.0},
        ]
        res = reconcile_orders_and_payments(orders, payments)
        self.assertEqual(res["matched"], 1)
        self.assertEqual(len(res["discrepancies"]), 2)


if __name__ == "__main__":
    unittest.main()
