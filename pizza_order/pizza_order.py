print("Welcome to Pizza Delivery!")

small_size = 15
medium_size = 20
large_size = 25

pepperoni_on_small_size = 1
pepperoni_on_medium_and_large_size = 2

cheese = 1

total = 0

size_of_pizza = input("What size pizza do you want? S, M, ro L: ")
if size_of_pizza == "S":
    total += small_size
    pepperoni_on_pizza = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni_on_pizza == "Y":
        total += pepperoni_on_small_size
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        if extra_cheese == "Y":
            total += cheese
    else:
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        if extra_cheese == "Y":
            total += cheese
elif size_of_pizza == "M":
    total += medium_size
    pepperoni_on_pizza = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni_on_pizza == "Y":
        total += pepperoni_on_medium_and_large_size
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        if extra_cheese == "Y":
            total += cheese
    else:
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        if extra_cheese == "Y":
            total += cheese
elif size_of_pizza == "L":
    total += large_size
    pepperoni_on_pizza = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni_on_pizza == "Y":
        total += pepperoni_on_medium_and_large_size
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        if extra_cheese == "Y":
            total += cheese
    else:
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        if extra_cheese == "Y":
            total += cheese
else:
    print("Sorry, I don't know how to handle this size.")

print(f"Your final bill is: {total}")



