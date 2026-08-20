# Setting some input variables to get user's name and favorite pizza topping
username = input("What is your name? ")
pizza_pref = input("What is your favorite pizza topping? ")

# Creating the messages to send to the user
greeting = "Hello, " + username + "!"
pizza_message = "You told me you like " + pizza_pref + " on your pizza!"

# Printing the messages we set earlier in the script with personalized info the user gave us
print(greeting + " " + pizza_message + " ")