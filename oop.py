class Car:
    # constructor
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    # method
    def drive(self):
        print(self.brand,f"is my dream car and {self.color} in color")

# create object
car1=Car("Lexus","Burgundry")
car1.drive()

# second class

class Country:
    def __init__(self,name,continent):
        self.name=name
        self.continent=continent
    def display(self):
        print(f"My dream country is {self.name} in {self.continent}")
country1=Country("Australia","Australia")
country1.display()

# third class
class Hobby:
    def __init__(self,name,time):
        self.name=name
        self.time=time
    def display_hobby(self):
        print(f"My favourite hobby is {self.name}, i play it {self.time} a week")
hobby1=Hobby("Hockey","Twice")
hobby1.display_hobby()


# Fourth class

class Fruits:
    def __init__(self,type,color,price):
        self.type=type
        self.color=color
        self.price=price
    def display_fruits(self):
        print(f"My favourite fruit is {self.type}, it costs {self.price} and {self.color} in color")
fruit1=Fruits("Mango","Yellow", "ksh.50")
fruit2=Fruits("Apple","Green","Ksh.60")
fruit3=Fruits("Banana","Yellow","Ksh.20")
fruit4=Fruits("Mango","green","Ksh.10")
fruit1.display_fruits()
fruit2.display_fruits()
fruit3.display_fruits()
fruit4.display_fruits()



