from driver import Driver

#data = ("Иванов", "Иван", "Иванович", 5)
#data = "Иванов;Иван;Иванович;5"
data = """
{
    "last_name": "Иванов",
    "first_name": "Иван",
    "patronymic": "Иванович",
    "experience_years": 5
}
"""
driver = Driver(data)

print(driver)
print(driver.to_short_string())