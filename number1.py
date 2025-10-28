# 🎯 Эксперимент 1: Прямые значения
def show_arguments(a, b, c):
    print(f"a = {a}, b = {b}, c = {c}")

print("=== Прямые значения ===")
show_arguments("hello", 123, True)

# 🎯 Эксперимент 2: Переменные как аргументы
name = "Алексей"
age = 25
city = "Москва"

print("=== Переменные как аргументы ===")
show_arguments(name, age, city)

# 🎯 Эксперимент 3: Смешанный подход
print("=== Смешанные аргументы ===")
show_arguments(name, 100, "тест")

# 🎯 Эксперимент 4: Твой тестовый пример
def test_comparison(actual_value, expected_value):
    print(f"Сравниваю: '{actual_value}' с '{expected_value}'")
    print(f"Результат: {actual_value == expected_value}")

print("=== Тестовые сравнения ===")
username = "test_user"
password = "12345"

test_comparison("test_user", username)      # Будет True
test_comparison("wrong_pass", password)     # Будет False
test_comparison(username, "test_user")      # Будет True