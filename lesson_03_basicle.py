# создайте список из трех (и более) животных, обладающих общей характе
# ристикой. Используйте цикл for для вывода названий всех животных.
# • Измените программу так, чтобы вместо простого названия выводилось сообщение,
# включающее это название, — например, «A dog would make a great pet».

animals = ["Dog", "cat ", "parrot"]
for animal in animals:
    print(f"A {animal} would make a great pet")

 # используйте цикл for для вывода чисел от 1 до 20
for i in range(1, 21):
    print(i)

# Покажите максимальное и минимальное значение
nams = list(range(1, 100))
print(min(nams))
print(max(nams))

 # создания списка нечетных чисел от 1 до 20. Выведите все числа в цикле for.
for i in range(1, 20, 2):
    print(i)

# Выводит сообщение «The irst three items in the list are:», а затем использует сегмент
# для вывода первых трех элементов из списка.
# • Выводит сообщение «Three items from the middle of the list are:», а затем использует
# сегмент для вывода первых трех элементов из середины списка.
# • Выводит сообщение «The last three items in the list are:», а затем использует сегмент
# для вывода последних трех элементов из списка.

text = "The irst three items in the list are"
print(text[:3])
print(text[15:18])
print(text[-3:])

# ***---***---***---
# ***---***---***---
# ***---***---***---
# ***---***---***---
# ***---***---***---
# ***---***---***---

for i in range(6):
    for j in range(3):
        for k in range(3):
            print("*", end="")
        for k in range(3):
            print("-", end="")
    print()