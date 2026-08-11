# создайте класс с именем User. Создайте два атрибута first_name и last_
# name, а затем еще несколько атрибутов, которые обычно хранятся в профиле пользователя.
# Напишите метод describe_user(), который выводит сводку с информацией о пользователе.
# Создайте еще один метод greet_user() для вывода персонального приветствия для поль
# зователя.
# Создайте несколько экземпляров, представляющих разных пользователей. Вызовите оба
# метода для каждого пользователя.
class User():
    def __init__(self,first_name, last_name, age, pol):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.pol = pol
    def describe_user(self):
        print(f"first_name:{self.first_name}, last_name:{self.last_name}, age:{self.age}, pol:{self.pol} ")

    def greet_user(self):
        print(f"hello: {self.first_name}, {self.last_name}, {self.age}, {self.pol} ")

user1 = User("Serg","Kono", "41", "man")
user2 = User("ANN","Kononenko", "38", "gerl")
user1.describe_user()
user1.greet_user()
user2.describe_user()
user2.greet_user()

# добавьте атрибут login_attempts в класс User из упражнения .
# Напишите метод increment_login_attempts(), увеличивающий значение login_
# attempts на 1. Напишите другой метод с именем reset_login_attempts(), обнуляющий зна
# чение login_attempts.
# Создайте экземпляр класса User и вызовите increment_login_attempts() несколько раз.
# Выведите значение login_attempts, чтобы убедиться в том, что значение было измене
# но правильно, а затем вызовите reset_login_

class User():
    def __init__(self,first_name, last_name, age, pol):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.pol = pol
        self. login_attempts = 0
    def describe_user(self):
        print(f"first_name:{self.first_name}, last_name:{self.last_name}, age:{self.age}, pol:{self.pol} ")

    def greet_user(self):
        print(f"hello: {self.first_name}, {self.last_name}, {self.age}, {self.pol} ")
    def increment_login_attemn(self):
        self.login_attempts += 1
    def reset_login_attempts(self):
        self.login_attempts = 0
user3 = User("Serg","Kono", "41", "man")
user3.increment_login_attemn()
print(user3.login_attempts)
user3.increment_login_attemn()
print(user3.login_attempts)
user3.reset_login_attempts()
print(user3.login_attempts)