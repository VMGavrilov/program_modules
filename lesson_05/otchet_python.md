# Отчёт · Проверка типов: Pylance и mypy

**Студент:** Гаврилов Владислав, РПО/1

## 1. Подготовка

![Расширения Python и Pylance](img/py-01-extensions.png)

![.vscode/settings.json с режимом basic, интерпретатор .venv внизу окна](img/py-02-settings.png)

## 2. Проверка в редакторе

```python
def add_numbers(a: int, b: int) -> int:
    return a + b


# Ошибки: передаем строку и None вместо чисел
add_numbers("один", 2)
add_numbers(5, None)
```

![Подчеркивание ошибок волнистой линией](img/py-03-squiggle.png)

![Подсказка Pylance при наведении на ошибку](img/py-04-hover.png)

### Разбор сообщения

| Часть сообщения | Что означает |
|-----------------|--------------|
| Argument of type "str" cannot be assigned to parameter "a" | В функцию, которая ждет целое число (int), передали строку (str) |
| "str" is not assignable to "int" | Программа не может использовать строку там, где ожидается число |
| Argument of type "None" cannot be assigned to parameter "b" | В функцию передали пустое значение (None) вместо ожидаемого числа |

![Список проблем в панели Problems](img/py-05-problems.png)

## 3. Проверка в терминале

```text
proba.py:6: error: Argument 1 to "add_numbers" has incompatible type "str"; expected "int"  [arg-type]
proba.py:7: error: Argument 2 to "add_numbers" has incompatible type "None"; expected "int"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
```

![Ошибки mypy в терминале](img/py-06-mypy-errors.png)

```text
Success: no issues found in 1 source file
```

## 4. Проект без аннотаций

| Этап | Итог mypy app |
|------|---------------|
| исходно | Found 33 errors in 12 files |
| после utils | Found 20 errors in 9 files |
| после domain | Found 10 errors in 5 files |
| после services | Found 2 errors in 2 files |
| после ui | Success: no issues found in 12 source files |

Модуль до и после — `app/utils/formatter.py`:

```python
def format_kopeks(kopeks):
    return f"{kopeks / 100:.2f} ₽".replace(",", " ").replace(".", ",")
```

```python
def format_kopeks(kopeks: int) -> str:
    return f"{kopeks / 100:.2f} ₽".replace(",", " ").replace(".", ",")
```

```text
Success: no issues found in 12 source files
............................................................
12 passed in 0.05s
================= Смена 15.11.2023 =================
Иванов Пётр          543,50 ₽
Петрова Анна         248,50 ₽
Сидоров Илья         772,00 ₽
================= Итого 4 937,50 ₽ =================
```

![Финальный вывод программы](img/py-07-final.png)

## 5. Выводы

В ходе выполнения работы я научился настраивать строгую проверку типов с помощью mypy и Pylance. Самым неожиданным оказалось то, что Python может отлавливать ошибки типов еще до запуска кода, что спасает от многих багов. Однако проверка типов не найдет логических ошибок, например, если функция вернет правильный тип данных, но с неверным значением.
