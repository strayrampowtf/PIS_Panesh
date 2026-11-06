from driver import Driver


driver = Driver.from_string("Иванов;Иван;Иванович;5")

print(driver.last_name)
print(driver.first_name)
print(driver.patronymic)
print(driver.experience_years)


first = Driver("Иванов", "Иван", "Иванович", 5)
second = Driver("Петров", "Петр", None, 10)


description = str(driver)
print("Начало")
print(description)