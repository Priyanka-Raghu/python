# division = 5/2
# power = 2**3
# multi = 4*10
# print(division)

# first_name = "Lakshmi"
# last_name = 'priyanka'

# full_name = first_name + " " + last_name

# long_line = "-"*20

# print(full_name)
# print(long_line)

# len(first_name)
# print(len(full_name))

# combine = first_name + str("20")

# multi_line = """
# I am a big string
# you can check
# """
# print(multi_line)

# age = 18
# is_eligible = age >= 18

# not is_eligible
# message = "I am " + str(age) + " of age"
# message = f"I am of {age} years of age"
# print(message)

# x = 10
# x += 20 
# print(x)

# my_name = "Priyanka"
# print(my_name.lower())
# print(my_name.upper())
# print(my_name.title())

# message = "I love Python programming language"
# print(message.startswith("I"))
# print(message.endswith("ge"))
# message = message.replace("Python", "Javascript")
# # print(message.replace("Python", "Javascript"))
# print(message)
# print(message.find("Javascript"))
# print(message.count("I"))

# temp = 15

# if temp >= 25 and temp <= 40:
#     print("Its cool")
# elif temp < 25 and temp > 15:
#     print("its snow")
# else:
#     print("its hot")

# for i in range(5):
#     print("hello world")

# for i in range(1,10):
#     print(i)

# for i in range(0,10,2):
#     print(i)

# name = "Python"
# for letter in name:
#     print(letter)

# colors = ["red", "orange", "yellow"]

# for color in colors:
#     print(f"I love {color}")

# list = [1,4,6,8,3,2]

# for i in list:
#     print(i)

# count = 0

# while count < 5:
#     print(count)
#     count = count + 1

# list prctice
# age = 15
# has_license = True

# orders = ["priya", age, 49, False, has_license]
# is_eligible = True

# orders.append(is_eligible)

# print(orders)
# orders.pop()
# orders[1] = 30
# orders.insert(1, "lucky")
# del orders[0] # remove by index
# orders.remove(49) # remove by value

# if "lucky" in orders:
#     print('found')
# else:
#     print("not found")

# numbers = [2,4,6,4,37,2]

# numbers = [num for num in numbers if num != 2]

# new_list = numbers.copy()
# new_list.append(34)
# print(numbers)
# print(new_list)

#dict practice
# person = {
#     "name": "priya",
#     "age": 20,
#     "place": "Hyd"
# }

# print(person["age"])
# person["place"] = "Vij"
# person["job"] = "software"
# del person["job"]
# person.update({"married": "yes", "fair": True})
# print(person.get("fair"))
# print(person.keys())
# print(person.values())
# print(person.items())

# tuple practice
# point = (3,2,5,7,8)
# x,y =point
# print(x)
# print(point[1])
# print(point[0:2])

#if we want to add value to tuple
# new = (4, point)
# print(new) 
# convert to list and add to tuple
# temp = list(point)
# temp[0] = 4
# point = tuple(temp)
# print(point)

#sets practice
# names = {"priya", "doondi", "tej", "raghu", "priya", "tej"}

# unique_names = set(names)

#functions
# central_tax = 1500
# def totalBill(amount):
#     tax = 0.15
#     print(f'used amount is {amount}')
#     return  amount + tax + central_tax
    
# print(totalBill(345))

# # return values from functions

# def numbers():
#     arr = [1,4,8,9,3,7]
#     return arr[0], arr[-1]

# f, l = numbers()
# print(f'first number is {f} and last number is {l} and addition is {f + l}')

# import math
# print(math.sqrt(15))

# import random
# print(random.randint(1,20))

# import datetime as dt
# print(dt.date.today())

# import json
# data = {"name": "priya", "age": 23 }
# print(json.dumps(data))

# import requests

# response = requests.get("https://jsonplaceholder.typicode.com/users/1")
# data = response.json()
# print(data.keys())
# print(data["name"])

# import pandas as pd

# data = {
#     'name': ['Alice', 'Bob', 'Charlie'],
#     'age': [25, 30, 35],
#     'city': ['NYC', 'LA', 'Chicago']
# }

# df = pd.DataFrame(data)
# print(df)

# class Dog:
#     def __init__(self, name, breed):
#         self.name = name
#         self.breed = breed

# dog1 = Dog("luc", "golden")
# dog2 = Dog("mud", "kjf")

# print(dog1.name)
# print(dog2.breed)

# inheritance in python
# Parent class - general animal
class Animal:
    def __init__(self, name):
        self.name = name
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"

# Child class - specific animal
class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

# Create a dog - using positional argument details
my_dog = Dog("Buddy")
# Or with named argument
my_dog2 = Dog(name="Max")

# Dog can do animal things (inherited)
print(my_dog.eat())    # Buddy is eating
print(my_dog.sleep())  # Buddy is sleeping

# Dog can also do dog things
print(my_dog.bark())   # Buddy says woof!

print(my_dog.bark())
