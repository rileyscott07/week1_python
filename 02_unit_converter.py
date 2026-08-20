# Getting the user's weight
user_weight = float(input("What is your weight in pounds? "))

# Defining the ratio from pounds to kilos
pounds_to_kilograms = 0.453592

# Converting the user's weight to kilos
user_in_kilos = user_weight*pounds_to_kilograms

# Displaying the user's weight in kilos that we just calculated
print("Your weight in kilograms is ", user_in_kilos)