import unittest
from stock import process_order, low_stock


class TestStock(unittest.TestCase):

    def test_order_within_stock(self):
        stock = {"boxes": 50}
        self.assertEqual(process_order(stock, {"boxes": 10}), "Order accepted")
        self.assertEqual(stock, {"boxes": 40})

    def test_order_equal_to_stock(self):
        stock = {"boxes": 50}
        self.assertEqual(process_order(stock, {"boxes": 50}), "Order accepted")
        self.assertEqual(stock, {"boxes": 0})

    def test_order_above_stock(self):
        stock = {"boxes": 50, "tape": 20}
        result = process_order(stock, {"boxes": 10, "tape": 21})
        self.assertEqual(result, "Order rejected: not enough tape")
        self.assertEqual(stock, {"boxes": 50, "tape": 20})

    def test_low_stock_boundary(self):
        self.assertEqual(low_stock({"boxes": 9, "tape": 10}), ["boxes"])

    def test_no_low_stock(self):
        self.assertEqual(low_stock({"boxes": 50}), [])

    def test_unknown_item(self):
        result = process_order({"boxes": 50}, {"pallets": 1})
        self.assertEqual(result, "Order rejected: unknown item pallets")

    def test_zero_quantity(self):
        result = process_order({"tape": 20}, {"tape": 0})
        self.assertEqual(result, "Order rejected: invalid quantity for tape")

    def test_negative_quantity(self):
        stock = {"tape": 20}
        result = process_order(stock, {"tape": -5})
        self.assertEqual(result, "Order rejected: invalid quantity for tape")
        self.assertEqual(stock, {"tape": 20})

    def test_nan_quantity(self):
        stock = {"boxes": 50}
        result = process_order(stock, {"boxes": float("nan")})
        self.assertEqual(result, "Order rejected: invalid quantity for boxes")
        self.assertEqual(stock, {"boxes": 50})

    def test_fractional_quantity(self):
        stock = {"boxes": 50}
        result = process_order(stock, {"boxes": 2.5})
        self.assertEqual(result, "Order rejected: invalid quantity for boxes")
        self.assertEqual(stock, {"boxes": 50})

    def test_boolean_quantity(self):
        stock = {"boxes": 50}
        result = process_order(stock, {"boxes": True})
        self.assertEqual(result, "Order rejected: invalid quantity for boxes")
        self.assertEqual(stock, {"boxes": 50})

    def test_text_quantity(self):
        stock = {"boxes": 50}
        result = process_order(stock, {"boxes": "2"})
        self.assertEqual(result, "Order rejected: invalid quantity for boxes")
        self.assertEqual(stock, {"boxes": 50})

    def test_missing_quantity(self):
        stock = {"boxes": 50}
        result = process_order(stock, {"boxes": None})
        self.assertEqual(result, "Order rejected: invalid quantity for boxes")
        self.assertEqual(stock, {"boxes": 50})

    def test_number_as_item(self):
        result = process_order({"boxes": 50}, {2: 1})
        self.assertEqual(result, "Order rejected: unknown item 2")

    def test_empty_order(self):
        result = process_order({"boxes": 50}, {})
        self.assertEqual(result, "Order rejected: empty order")


if __name__ == "__main__":
    unittest.main()
