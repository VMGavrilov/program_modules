def add_numbers(a: int, b: int) -> int:
    return a + b


# Ошибки: передаем строку и None вместо чисел
add_numbers("один", 2) 
add_numbers(5, None)