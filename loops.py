num=5

while num<=15:
    print(num)
    num+=2


# while loop

num5=100

while num5>=5:
    print(num5,"Faith")
    num5-=5


# create a script starting with 50

num2=50

while num2>=0:
    print(num2)
    num2-=5

secret=7
guess=0

while guess!=secret:
    guess=int(input("Enter the number"))
    if guess== secret:
        print("correct")
    else:
        print("Try again")

cars=["Mercedes", "Volvo", "BMW", "Mazda", "Subaru"]
for i in cars:
    print(i)
    