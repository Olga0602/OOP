class Movie:
    def show_info(self):
        print(self.title,self.year)

movie1 = Movie()
movie1.title = "Неподдающиеся" 
movie1.year = 1959
movie1.show_info()

movie2 = Movie()
movie2.title = "Девчата"
movie2.year = 1962
movie2.show_info()

class Phone:
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price

    def show_phone(self):
        print(self.brand)

    def buy(self):
        print(f"Телефон был куплен за",self.price)

phone1 = Phone("Айфон 13", 1000)
phone1.show_phone()
phone1.buy()


class Person:
    def set_name(self,name):
        self.name = name
        
    def introduce(self):
        print(f"Меня зовут {self.name}")

person1 = Person()
person1.set_name("Olga")
person1.introduce()

class Students:
    def __init__(self,name):
        self.name = name

    def show_info(self):
        print(f"Cтудент: {self.name}")

student1 = Students("Olga")
student2 = Students("Max")
student3 = Students("Alex")

student1.show_info()
student2.show_info()
student3.show_info()

class Customer:
    def __init__(self,name):
        self.name = name
    
class Store:
    def __init__(self,store_name):
        self.store_name = store_name
    def place_order(self,customer):
        print(f"Клиент {customer.name} выполнил заказ в магазине {self.store_name}!")

customer = Customer("Иванов")
store = Store("ABC")
store.place_order(customer)

class Battery:
    def __init__(self,capacity):
        self.capacity = capacity

class Smartphone:
    def __init__(self,battery):
        self.battery = battery
    def show_info(self):
        print(f"Емкость батареи:{self.battery.capacity}")

battery = Battery("Средняя")
smartphone = Smartphone(battery)
smartphone.show_info()
