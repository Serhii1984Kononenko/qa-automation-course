# Пользователь вводит с клавиатуры три числа. В зависимости от выбора пользователя программа выводит на экран максимум из трёх, минимум.
try:
    num1 = int(input("Enter number: "))
    num2 = int(input("Enter number: "))
    num3 = int(input("Enter number: "))
    if num2 <= num1 >= num3:
        print(f"Max number {num1}")
    elif num1 <= num2 >= num3:
        print(f"Max number {num2}")
    elif num1 <= num3 >= num2:
        print(f"Max number {num3}")
    if num2 >= num1 <= num3:
        print(f"Min number {num1}")
    elif num1 >= num2 <= num3:
        print(f"Min number {num2}")
    elif num1 >= num3 <= num2:
        print(f"Min number {num3}")
except ValueError:
    print("Введите число")

# Создайте переменную с именем alien_color и присвойте ей значение 'green', 'yellow' или 'red'.
# Напишите команду if для проверки того, что переменная содержит значение 'green'.
# Если условие истинно, выведите сообщение о том, что игрок только что заработал 5 очков.
alien_color = ['green', 'yellow', 'red']
if 'green' in alien_color:
    print("Игрок только что заработал 5 очков.")


