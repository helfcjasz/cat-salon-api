from datetime import date, time
from decimal import Decimal
from lab6.Visit_obj import Visit

print("correct visit: \n")
visit1 = Visit("Люся", "сибірська", Decimal("3.1"), True, "Вичісування", date(2026, 12, 10), time(10, 0))

print(
    f"saved:\nName: {visit1.cat_name} \nBreed: {visit1.cat_breed} \nWeight: {visit1.cat_weight} "
    f"\nAggressive: {visit1.is_aggressive} \nServices: {visit1.services} "
    f"\nDate: {visit1.service_date} \nTime: {visit1.service_time} \nStatus: {visit1.status}"
)

visit1.cat_weight = Decimal("4.5")
print("\nchanged weight to acceptable value:", visit1.cat_weight)

visit1.service_date = date(2026, 11, 1)
visit1.check_expiration()
print("status after past date:", visit1.status)


print("\ninvalid cat name: ")
try:
    visit2 = Visit("", "сіамська", Decimal("4.0"), False, "Вичісування", date(2026, 12, 10), time(12, 0))
except ValueError as e:
    print(e)

print("\ninvalid cat weight: ")
try:
    visit3 = Visit("Гігант", "мейн-кун", Decimal("28.5"), False, "Купання", date(2026, 12, 10), time(14, 0))
except ValueError as e:
    print(e)

print("\ninvalid services: ")
try:
    visit1.services = ""
except ValueError as e:
    print(e)