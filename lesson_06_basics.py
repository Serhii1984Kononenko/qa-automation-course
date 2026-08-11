# Напишите функцию display_message() для вывода сообщения. Вызовите функцию и убедитесь в том, что сообщение выво
# дится правильно.

def display_message():
    print(f"Hello")
display_message()

# напишите функцию favorite_book(), которая получает один пара
# метр title. Функция должна выводить сообщение вида «One of my favorite books is Alice in
# Wonderland». Вызовите функцию и убедитесь в том, что название книги правильно пере
# дается как аргумент при вызове функции.

def favorite_book(title):
    print(f"One of my favorite books is {title}")
favorite_book("Alice in Wonderland")


# напишите функцию make_shirt(), которая получает размер футболки
# и текст, который должен быть напечатан на ней. Функция должна выводить сообщение
# с размером и текстом.
# Вызовите функцию с использованием позиционных аргументов. Вызовите функцию во
# второй раз с использованием именованных аргументов.

def make_shirt(size, text):
    print(f"{size} {text}")
make_shirt("l", 'man')
make_shirt("xl", 'maans')

# измените функцию make_shirt(), чтобы по умолчанию футболки
# имели размер L и на них выводился текст «I love Python». Создайте футболку с размером L
# и текстом по умолчанию, а также футболку любого размера с другим текстом.

def make_shirt(size = "L", text = "I love Python"):
    print(f"{size} {text}")
make_shirt()
make_shirt("S","smol")


# напишите функцию city_country(), которая получает название го
# рода и страну. Функция должна возвращать строку в формате "Santiago, Chile". Вызовите
# свою функцию по крайней мере для трех пар «город — страна» и выведите возвращенное
# значение.

def city_country(city, country):
    full_si_coutry = f"{city} {country}"
    return full_si_coutry
mus_1 = city_country("KH", "UA")
mus_2 = city_country("as", "po")
mus_3 = city_country("gt", "yt")

print(mus_1, mus_2, mus_3)

# создайте список с серией коротких сообщений. Передайте список функ
# ции show_messages(), которая выводит текст каждого сообщения в списке.

def sms (info):
    print(info)

all_info =["hi", 'stop', 'go']
sms(all_info)


# напишите функцию, которая получает список компонентов сэндвича.
# Функция должна иметь один параметр для любого количества значений, переданных при
# вызове функции, и выводить описание заказанного сэндвича. Вызовите функцию три раза
# с разным количеством аргументов.

def sandwich(*components):
    print(f'I wont {components}')
sandwich("cheese", "maet")
sandwich('ketchup', "cheese", "maet")
