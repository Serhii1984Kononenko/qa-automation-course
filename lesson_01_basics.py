# Пользователь вводит с клавиатуры три числа. В зависимости от выбора пользователя программа выводит на экран максимум из трёх, минимум.
nam1 = int(input("Enter namber: "))
nam2 = int(input("Enter namber: "))
nam3 = int(input("Enter namber: "))
if nam2 <= nam1 >= nam3:
    print(f"Max number {nam1}")
elif nam1 <= nam2 >= nam3:
    print(f"Max number {nam2}")
elif nam1 <= nam3 >= nam2:
    print(f"Max number {nam3}")

if nam2 >= nam1 <= nam3:
    print(f"Min number {nam1}")
elif nam1 >= nam2 <= nam3:
    print(f"Min number {nam2}")
elif nam1 >= nam3 <= nam2:
    print(f"Min number {nam3}")
# Создайте переменную с именем alien_color и присвойте ей значение 'green', 'yellow' или 'red'.Напишите команду if для проверки того, что переменная содержит значение
# 'green'. Если условие истинно, выведите сообщение о том, что игрок только что заработал 5 очков.

alien_color = ['green', 'yellow', 'red']
if 'green' in alien_color:
    print("You win 5$")


