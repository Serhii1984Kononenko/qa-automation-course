#  киоск с мороженым — особая разновидность ресторана. Напиши
# те класс IceCreamStand, наследующий от класса Restaurant.
# Добавьте атрибут с именем flavors для хранения списка сортов мороже
# ного. Напишите метод, который выводит этот список. Создайте экземпляр IceCreamStand
# и вызовите этот метод.


class Restaurant():
    def __init__ (self,restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(self.restaurant_name)
        print(self.cuisine_type)
    # def open_restaurant(self):
    #     print("Restoran open")
    # def set_number_served(self, num):
    #     self.number_served = num

class IceCreamStand (Restaurant):
    def __init__ (self,restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = []
    def all_flauver(self, new_flauver):
        self.flavors = new_flauver
iceCreamStand = IceCreamStand("vgrfd", "rger")
iceCreamStand.all_flauver(5)
print(iceCreamStand.flavors)