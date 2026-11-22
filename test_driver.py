import unittest
from decimal import Decimal

from driver import Driver


class TestDriver(unittest.TestCase):

    def setUp(self):
        # Keep tests independent of each other.
        Driver.total_drivers = 0
        Driver.company_credit = Decimal('0')

    def test_initial_state(self):
        driver = Driver('Ali123', (1, 2))
        self.assertEqual(driver.status, 'FREE')
        self.assertEqual(driver.credit, Decimal('0'))
        self.assertEqual(Driver.total_drivers, 1)

    def test_deliver_updates_position_to_destination(self):
        # Asymmetric destination so a swapped x/y cannot go unnoticed.
        driver = Driver('Ali123', (1, 2))
        driver.assign_order(Decimal('100'), (3, 7))
        driver.deliver()
        self.assertEqual(driver.position, (3, 7))
        self.assertEqual(driver.status, 'FREE')

    def test_deliver_splits_payment_80_20(self):
        driver = Driver('Ali123', (1, 2))
        driver.assign_order(Decimal('100'), (3, 7))
        driver.deliver()
        self.assertEqual(driver.credit, Decimal('80'))
        self.assertEqual(Driver.company_credit, Decimal('20'))

    def test_assign_order_when_busy_raises(self):
        driver = Driver('Ali123', (1, 2))
        driver.assign_order(Decimal('100'), (3, 7))
        with self.assertRaises(RuntimeError):
            driver.assign_order(Decimal('50'), (4, 4))

    def test_deliver_without_order_raises(self):
        driver = Driver('Ali123', (1, 2))
        with self.assertRaises(RuntimeError):
            driver.deliver()

    def test_invalid_username_raises(self):
        with self.assertRaises(ValueError):
            Driver('', (1, 2))
        with self.assertRaises(ValueError):
            Driver('Ali 123', (1, 2))


if __name__ == '__main__':
    unittest.main()
