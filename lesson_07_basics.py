# создайте класс с именем Restaurant. Метод __init__() класса Restaurant
# должен содержать два атрибута: restaurant_name и cuisine_type. Создайте метод describe_
# restaurant(), который выводит два атрибута, и метод open_restaurant(), который выводит
# сообщение о том, что ресторан открыт.
# Создайте на основе своего класса экземпляр с именем restaurant. Выведите два атрибута
# по отдельности, затем вызовите оба метода.
class Restaurant():
    def __init__ (self,restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(self.restaurant_name)
        print(self.cuisine_type)
    def open_restaurant(self):
        print("Restoran open")

my_restoran = Restaurant("Som", "lol")
print(my_restoran.restaurant_name)
print(my_restoran.cuisine_type)
my_restoran.describe_restaurant()
my_restoran.open_restaurant()


# начните с класса из упражнения выше. Создайте три разных экземпляра,
# вызовите для каждого экземпляра метод describe_restaurant().
new_restoran = Restaurant ("Ann", "Kon")
old_restoran = Restaurant("dsa", "sdf")
cool_restoran = Restaurant("Cool", "ros")
new_restoran.describe_restaurant()
old_restoran.describe_restaurant()
cool_restoran.describe_restaurant()

# Добавьте атрибут
# number_served со значением по умолчанию 0; он представляет количество обслуженных
# посетителей. Создайте экземпляр с именем restaurant. Выведите значение number_served,
# потом измените и выведите снова.
# Добавьте метод с именем set_number_served(), позволяющий задать количество обслужен
# ных посетителей. Вызовите метод с новым числом, снова выведите значение.


class Restaurant():
    def __init__ (self,restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(self.restaurant_name)
        print(self.cuisine_type)
    def open_restaurant(self):
        print("Restoran open")
    def set_number_served(self, num):
        self.number_served = num
restaurant = Restaurant("Som", "lol")
print(restaurant.number_served)
restaurant.set_number_served(4)
print(restaurant.number_served)
