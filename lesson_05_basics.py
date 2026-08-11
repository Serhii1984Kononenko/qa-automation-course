# Сохраните имя, фамилию, возраст и город, в котором живет этот человек. Словарь дол
# жен содержать ключи с такими именами, как first_name, last_name, age и city. Выведите
# каждый фрагмент информации, хранящийся в словаре.

frend = {
    'first_name': "Dima",
    'last_name': "Semionov",
    'age': 42,
    'city': 'Kharkiv'
}
print(frend['first_name'])
print(frend['last_name'])
print(frend['age'])
print(frend['city'])

# вывести только ключи

for i in frend.keys():
    print(i)
# Вывести только значения

for i in frend.values():
    print(i)