import unittest

from orders import biggest_order, line_total, order_total

LINES = [{"price": 12.50, "quantity": 2}, {"price": 18.00, "quantity": 1}]


class OrdersTest(unittest.TestCase):
    def test_line_total(self):
        self.assertEqual(line_total(12.50, 2), 25.00)

    def test_order_total_without_a_discount(self):
        self.assertEqual(order_total(LINES), 43.00)

    def test_order_total_with_a_discount(self):
        self.assertEqual(order_total(LINES, discount_percent=10), 38.70)

    def test_biggest_order(self):
        small, big = {"id": 1, "lines": LINES[1:]}, {"id": 2, "lines": LINES}
        self.assertEqual(biggest_order([small, big])["id"], 2)


if __name__ == "__main__":
    unittest.main()
