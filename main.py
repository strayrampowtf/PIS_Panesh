from driver import Driver


driver = Driver.from_string("Иванов;Иван;Иванович;5")

print(driver.last_name)
print(driver.first_name)
print(driver.patronymic)
print(driver.experience_years)