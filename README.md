# Python Unit Testing Practice

## 🇬🇧 English

### Description

This project was developed as part of the Python Developer 2.0 course at ProductStar.

The purpose of this practical assignment is to demonstrate automated unit testing using Python's built-in unittest framework.

### Tasks

#### Task 1 — Calculator Testing
- Addition
- Subtraction
- Multiplication
- Division
- Division by zero handling
- Invalid operation handling

#### Task 2 — Parameterized Testing
- Checking whether a number is even
- Testing positive and negative numbers
- Testing zero
- Using subTest() for multiple test cases

#### Task 3 — Exception Testing
- Testing correct division
- Handling ZeroDivisionError
- Using assertRaises() to verify exceptions

### Technologies

- Python 3.11
- unittest (PyUnit)
- Git & GitHub
- PyCharm

### Project Structure

| File | Description |
|------|-------------|
| calculator.py | Calculator implementation |
| test_calculator.py | Calculator tests |
| even.py | Even number validation |
| test_even.py | Parameterized tests |
| safe_divide.py | Division function |
| test_safe_divide.py | Exception handling tests |

### Running Tests

Clone the repository:

```bash
git clone https://github.com/rakhim-musanipov/python-unittest-practice.git
cd python-unittest-practice
```

Run all tests:

```bash
python -m unittest discover -v
```

No external dependencies are required.

### Test Results

- 9 test methods passed
- 5 parameterized subtests
- 0 failures
- 0 errors

---

## 🇷🇺 Русская версия

### Описание

Проект выполнен в рамках курса «Профессия: Python-разработчик 2.0» от ProductStar.

Цель практической работы — освоить автоматическое модульное тестирование с использованием встроенной библиотеки unittest.

### Выполненные задания

#### Задача 1 — Тестирование калькулятора
- Сложение
- Вычитание
- Умножение
- Деление
- Проверка деления на ноль
- Проверка неизвестной операции

#### Задача 2 — Параметрическое тестирование
- Проверка чётности числа
- Тестирование положительных и отрицательных чисел
- Проверка нуля
- Использование метода subTest()

#### Задача 3 — Тестирование исключений
- Проверка корректного деления
- Обработка ZeroDivisionError
- Использование метода assertRaises()

### Используемые технологии

- Python 3.11
- unittest (PyUnit)
- Git и GitHub
- PyCharm

### Запуск тестов

```bash
python -m unittest discover -v
```

Установка дополнительных библиотек не требуется.

### Результаты тестирования

- Успешно пройдено 9 тестовых методов
- Выполнено 5 параметрических подтестов
- Ошибок и проваленных проверок нет

---

## Author / Автор

**Rakhim Musanipov**

GitHub: [rakhim-musanipov](https://github.com/rakhim-musanipov)
