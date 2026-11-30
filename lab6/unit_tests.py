import unittest
from datetime import date, time
from decimal import Decimal
from lab6.Visit_obj import Visit


class TestVisitInvariants(unittest.TestCase):

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Visit(
                cat_name="",
                cat_breed="сіамська",
                cat_weight=Decimal("4.0"),
                is_aggressive=False,
                services="Вичісування",
                service_date=date(2026, 12, 10),
                service_time=time(10, 0),
            )

    def test_invalid_weight(self):
        visit = Visit(
            cat_name="Люся",
            cat_breed="сибірська",
            cat_weight=Decimal("3.1"),
            is_aggressive=True,
            services="Вичісування",
            service_date=date(2026, 12, 10),
            service_time=time(10, 0),
        )
        with self.assertRaises(ValueError):
            visit.cat_weight = Decimal("25.0")

    def test_empty_services(self):
        with self.assertRaises(ValueError):
            Visit(
                cat_name="Марсік",
                cat_breed="британський",
                cat_weight=Decimal("4.8"),
                is_aggressive=False,
                services="",
                service_date=date(2026, 12, 10),
                service_time=time(15, 0),
            )

    def test_check_expiration(self):
        visit = Visit(
            cat_name="Мія",
            cat_breed="метис",
            cat_weight=Decimal("3.4"),
            is_aggressive=False,
            services="Купання",
            service_date=date(2026, 11, 1),
            service_time=time(13, 0),
        )
        visit.check_expiration()
        self.assertEqual(visit.status, "expired")


if __name__ == "__main__":
    unittest.main()