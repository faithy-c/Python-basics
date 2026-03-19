Age=int(input(" Enter your age:"))
while Age<0:
    print("Age cant be positive")
    Age=int(input(" Enter your age:"))
print(f"You are {Age} years old")



Fruit=input("what is your faourite fruit(q to quit):")

while not Fruit== "q":
    print(f"My favourite fruit is {Fruit}")
    Fruit=input("what is your faourite fruit(q to quit):")
print("Byee")

School=input("Enter your dream school(w to quit):")
while School=="Chuka university":
    print("Choose another school")
    School=input("Enter your dream school(w to quit):")
print("Congratulations")