
from abc import  ABC, abstractmethod
class Product(ABC):
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = int(price)
        self.__quantity = quantity



    def set_price(self, new_price):
        if new_price >= 0:
            self.__price = new_price

        else:
            print("Not a valid price")



    def get_price(self):
        return int(self.__price)


    def get_name(self):
        return self.__name


    def get_quantity(self):
        return self.__quantity
    @abstractmethod
    def display_product(self):
        pass
        # return f"Product : {self.get_name()}, Quantity : {self.get_quantity()} Price: {self.__price}"





class Book(Product):
    def __init__(self,name, price, quantity, author):
        super().__init__(name, price, quantity)
        self.author = author


    def display_product(self):
        return f"Product : {self.get_name()}, Author : {self.author}, Quant: {self.get_quantity()}, Price: {self.get_price()}"




class Electronic(Product):
    def __init__(self, name, price, quantity, brand):
        super().__init__(name, price, quantity)
        self.brand = brand



    def display_product(self):
        return f"Product : {self.get_name()}, Brand: {self.brand}, Price: {self.get_price()}, Quant: {self.get_quantity()}"




class Cloth(Product):

    def __init__(self, name, price, quantity,category):
        super().__init__(name, price, quantity)
        self.category = category


    def display_product(self):
        return f"Product : {self.get_name()}, Cat: {self.category}, Price: {self.get_price()}, Quant: {self.get_quantity()}"



class HomeAppliance(Product):
    pass






products = [Book("The Hobbit", 15.99, 5, "J.R.R. Tolkien"),Electronic("AC", 1000, 1, "LG"), Cloth("Jacket", 100, 1, "Men")]


for product in products:
    print(product.display_product())

product1= Product("laptop", 1000, 1)
book1 = Book("The Hobbit", 15.99, 5, "J.R.R. Tolkien")
elect1 = Electronic("AC", 1000, 1, "LG")
cloth1 = Cloth("Jacket", 100, 1, "Men",)
homeapp1 = HomeAppliance("Oven", 50, 1)

print(homeapp1.display_product())


print(cloth1.category)
print(cloth1.display_product())


print(elect1.brand)
print(elect1.display_product())

print(book1.display_product())
print(book1.author)

product1.set_price(1200)
print(product1.get_price())
print(product1.display_product())

product1.set_price(1200)
print(product1.get_price())
print(product1.display_product())