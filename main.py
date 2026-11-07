from driver import Driver
from driver_mapper import DriverMapper


first = Driver("Иванов", "Иван", "Иванович", 5)
second = Driver.from_string("Иванов;Иван;Иванович;5")

data = """
{
    "last_name": "Петров",
    "first_name": "Петр",
    "patronymic": null,
    "experience_years": 10
}
"""

third = Driver.from_json(data)

summary = DriverMapper.to_summary(
    first.last_name,
    first.first_name,
    first.patronymic,
)

print(first)
print(first.to_short_string())
print(summary)

print(second)
print(third)
print(third.to_short_string())

print(first == second)
print(first is second)
print(first == third)