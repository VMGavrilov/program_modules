# Отчёт · Проверка типов: Pylance и mypy

**Студент:** Гаврилов Владислав, группа РПО/1
**Номер в журнале:** 6, вариант шага 4: 1

Работа выполнена на втором архиве проекта «Отчёт кафе»
(`lesson_06/otchet-kafe-start`), глава 4.3.

## 1. Редактор до настройки

В корне проекта создан файл `proba.py` с двумя неверными вызовами:
`format_title(40)` и `format_kopeks("1250")`. Выбран интерпретатор
из окружения проекта, внизу справа окна написано `.venv (Python 3.12.16)`.

![proba.py в режиме off](img/06-01-off.png)

В режиме `off` в файле подчёркнуто **0** аргументов. Ошибки типов в этом
режиме не показываются, аннотации идут только в подсказки.

## 2. Включение режима basic

Настройка `python.analysis.typeCheckingMode` выбрана на вкладке **Workspace**,
поэтому VS Code записал её в файл `.vscode/settings.json` внутри проекта.

![settings.json с режимом basic](img/06-02-settings.png)

## 3. Ошибки в редакторе

После смены режима в `proba.py` подчёркнуты **40** и **"1250"**. На вкладке
после имени файла стоит цифра **2**.

![Подчёркнутые аргументы в proba.py](img/06-03-squiggle.png)

Сообщение над `40`:

![Сообщение Pylance над 40](img/06-04-hover.png)

Pylance называет тип переданного значения `int`. Параметр `text`
функции `format_title` ожидает тип `str`. Правило, по которому
выдано сообщение, называется `reportArgumentType`.

## 4. Моя ошибка и панель Problems

Мой вариант — **1**. В `proba.py` добавлен вызов `name = normalize_name(42)`, он стоит
в последней строке. Функция объявлена в модуле `app.utils.text`, её подпись:
`def normalize_name(name: str) -> str:`.

![Панель Problems с тремя ошибками](img/06-05-problems.png)

В панели Problems у `proba.py` **3** ошибки. Моя ошибка стоит
на месте `[Ln 8, Col 30]`, её короткая причина в конце сообщения:
`"int" is not assignable to "str"`.

## 5. Четыре режима на одном файле

Файл `rezhimy.py` проверен во всех четырёх режимах.
Число сообщений в панели Problems:

| Режим | Сообщений |
|---|---|
| `off` | 0 |
| `basic` | 1 |
| `standard` | 2 |
| `strict` | 2 |

![rezhimy.py в режиме strict](img/06-06-strict.png)

Только в `standard` и `strict` появилось сообщение про переменную
`label`: `"label" is possibly unbound`. После опыта возвращён режим `basic`.

## 6. Ошибки в терминале

Версия mypy: `mypy 1.15.0`. Команда `mypy proba.py` закончилась строкой
`Found 3 errors in 1 file (checked 1 source file)`.

![mypy proba.py с ошибками](img/06-07-mypy-errors.png)

Строка с моей ошибкой: `proba.py:12: error: Argument 1 to "normalize_name" has incompatible type "int"; expected "str"  [arg-type]`.
В сообщении mypy параметр назван `Argument 1`, а Pylance называл его `name`.

## 7. Исправление

Исправленные вызовы:

| Было | Стало |
|---|---|
| `format_title(40)` | `format_title("40")` |
| `format_kopeks("1250")` | `format_kopeks(1250)` |
| `name = normalize_name(42)` | `name = normalize_name("42")` |

После сохранения файла проверка повторена.

![mypy без ошибок](img/06-08-mypy-success.png)

`mypy proba.py`: `Success: no issues found in 1 source file`.
`mypy app`: `Success: no issues found in 12 source files`.

Первая строка списка: `app/domain/order.py:7: error: Function is missing a type annotation  [no-untyped-def]`.

## 8. Какой тип видит проверка

![Тип bounds в редакторе и в терминале](img/06-10-tip.png)

Pylance при наведении на `bounds` показал `tuple[int, int]`. mypy в строке
`reveal_type` вывел `Revealed type is "tuple[builtins.int, builtins.int]"`.

## 9. Итог

Если Pylance ошибок не показывает, а mypy показывает, первым делом
проверяю, **запущен ли mypy в правильном виртуальном окружении (`.venv`) и читает ли он настройки из `pyproject.toml`**.

Не получилось: **Заставить `rezhimy.py` показать ошибку на неинициализированную переменную в режиме `basic` (она появляется только в `standard`).**

ИИ: использовался для генерации шаблона ответа.