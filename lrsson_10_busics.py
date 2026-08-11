#  возьмите последнюю версию класса Restaurant
# и сохраните ее в модуле. Создайте отдельный файл, импортирующий класс Restaurant.
# Создайте экземпляр Restaurant и вызовите один из методов Restaurant, чтобы показать,
# что команда import работает правильно.

from lesson_09_busics import Restaurant

rest = Restaurant("ASD", "loghj")
rest.describe_restaurant()
print(rest.describe_restaurant())