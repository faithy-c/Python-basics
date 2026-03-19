# list datastructures
# ordered
# indexed
# changeable/mutable

names=["Faith", "Jane", "Mary", "John", "Peter"]
names[0]="Faith"
names.append("Kendi")
names.insert(1, "Joy")
print(names)
print(f"My Name is {names [0]}")

# tuples datastructures
# ordered
# indexed
# unchangeable/immutable

country=("Kenya","Uganda","Rwanda","Tanzania")
print(country)
print(f" I was born in {country [3]}")


# set datastructure
# unordered
# no index

cars={"Mazda","BMW","Toyota","Subaru","Jeep","Nissan"}
print(cars)



# dictionary datastructures
# key value pair
# mutable
staff={"name":"Faith","Age":30,"salary":"Ksh.300,000/="}
print(f"Employee name is {staff['name']}")
print(f"Employee age is {staff['Age']}")
