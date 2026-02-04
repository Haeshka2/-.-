# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


class Worker:

    def __init__(self, surname=None, initials=None, position=None, salary=None, year_of_employment=None):
        self._surname = surname
        self._initials = initials
        self._position = position
        self._salary = salary
        self._year_of_employment = year_of_employment

    # Методы для изменения полей
    def set_surname(self, surname):
        self._surname = surname

    def set_initials(self, initials):
        self._initials = initials

    def set_position(self, position):
        self._position = position

    def set_salary(self, salary):
        self._salary = salary

    def set_year_of_employment(self, year_of_employment):
        self._year_of_employment = year_of_employment

    # Метод для отображения полей
    def display_info(self):
        print(f"Фамилия: {self._surname}")
        print(f"Инициалы: {self._initials}")
        print(f"Должность: {self._position}")
        print(f"Зарплата: {self._salary}")
        print(f"Год поступления на работу: {self._year_of_employment}")

    # Метод расчёта стажа
    def calculate_experience(self, current_year):
        return current_year - self._year_of_employment

# Пример использования класса
workers = []

# Ввод данных с клавиатуры
for i in range(int(input("Введите количество работников: "))):
    surname = input("Фамилия: ")
    initials = input("Инициалы: ")
    position = input("Должность: ")
    salary = int(input("Зарплата: "))
    year_of_employment = int(input("Год поступления на работу: "))

    worker = Worker(surname, initials, position, salary, year_of_employment)
    workers.append(worker)

# Вывод фамилий работников с стажем больше заданного значения
experience_threshold = int(input("Введите минимальный стаж для поиска: "))
current_year = 2026
found = False

for worker in workers:
    if worker.calculate_experience(current_year) > experience_threshold:
        print(worker._surname)
        found = True

if not found:
    print("Работников с таким стажем нет.")
