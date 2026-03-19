age=int(input("Enter your age:"))
if age>=18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


marks=int(input("Enter your math results:"))
if marks>=70:
    print("Excellent")
else:
    print("Pull up your socks")


# if else and elif statements


temperature=int(input("Enter the Temperature in celcus:"))
if temperature>=30:
    print("It is a very hot day")
elif temperature>=20:
    print("A chilly Morning")
elif temperature<=10:
    print("A very cold day")
else:
    print("It is a cool day")
