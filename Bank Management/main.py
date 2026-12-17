import json # Import the json module for working with JSON data
import random # Import the random module for generating random numbers
import string # Import the string module for working with strings
from pathlib import Path 

class Bank:
    database = "Dummy_Data.json" # Define the database file name
    data = [] # Will use this list to store the data from the JSON file 
    
    try:
        if Path(database).exists(): # Check if the database file exists
            with open(database, "r") as fs: # Open the database file in read mode
                data = json.load(fs) # Load the data from the JSON file into the data list
        else:
            print("No such file exists in the directory")
    except Exception as err:
        print(f"Error: {err}") 

    @classmethod
    def __update(cls): # Update the database file with the current data and it is a private method that is not accessible outside the class
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __account_generator(cls):
        return "".join(random.choices(string.digits, k=11)) # Generate a random 11-digit account number

    def Create_Account(self):
        info = {
            "name": input("Enter your name: "), # Prompt the user for their name
            "age": int(input("Enter your age: ")), # Prompt the user for their age
            "email": input("Enter your email: "), # Prompt the user for their email
            "pin": int(input("Enter your 4-digit pin: ")), # Prompt the user for their pin
            "account_number": Bank.__account_generator(), # Generate a random account number
            "balance": 0 # Initialize the account balance to 0
        }
        if info["age"] < 18 or len(str(info["pin"])) != 4: # Check if the user is under 18 years old or if the pin is not 4 digits long
            print("You are not eligible to create an account") 
        else:
            print(f"Your account number is: {info['account_number']}") # Print the generated account number
            print("Account created successfully")
            Bank.data.append(info)
            Bank.__update()

    def Deposit_Money(self):
        accnumber = input("Enter your account number: ") # Prompt the user for their account number
        pin = int(input("Enter your pin: ")) # Prompt the user for their pin

        userdata = [i for i in Bank.data if i["account_number"] == accnumber and i["pin"] == pin] # Find the user data that matches the account number and pin
        if userdata == []: # Check if the user data is empty
            print("Invalid account number or pin")
        else:
            amount = int(input("Enter the amount to deposit: ")) # Prompt the user for the amount to deposit
            if amount <= 0: # Check if the amount is less than or equal to 0
                print("Invalid amount")
            else:
                print(userdata)
                userdata[0]["balance"] += amount # Add the deposit amount to the user's balance
                Bank.__update() # Update the database with the new balance
                print(f"Deposit successful. Your new balance is: {userdata[0]['balance']}") # Print the new balance
    
    
    def Withdraw_Money(self):
        accnumber = input("Enter your account number: ") # Prompt the user for their account number
        pin = int(input("Enter your pin: ")) # Prompt the user for their pin

        userdata = [i for i in Bank.data if i["account_number"] == accnumber and i["pin"] == pin] # Find the user data that matches the account number and pin
        if userdata == False: # Check if the user data is empty
            print("Invalid account number or pin")
        else:
            amount = int(input("Enter the amount to withdraw: ")) # Prompt the user for the amount to withdraw
            if amount <= 0 or amount > userdata[0]["balance"]: # Check if the amount is less than or equal to 0 or greater than the balance
                print("Invalid amount")
            else:
                userdata[0]["balance"] -= amount # Subtract the withdrawal amount from the user's balance
                Bank.__update() # Update the database with the new balance
                print(f"Withdrawal successful. Your new balance is: {userdata[0]['balance']}") # Print the new balance

    def Show_Details(self):
        accnumber = input("Enter your account number: ") # Prompt the user for their account number
        pin = int(input("Enter your pin: ")) # Prompt the user for their pin
        
        userdata = [i for i in Bank.data if i["account_number"] == accnumber and i["pin"] == pin] # Find the user data that matches the account number and pin
        if userdata == False: # Check if the user data is empty
            print("Invalid account number or pin")
        else:
            print("Your account details are:")
            for i in userdata[0]: # Loop through the user data and print the details
                print(f"{i}: {userdata[0][i]}")


    def Update_Details(self):
        accnumber = input("Enter your account number: ") # Prompt the user for their account number
        pin = int(input("Enter your pin: ")) # Prompt the user for their pin
        
        userdata = [i for i in Bank.data if i["account_number"] == accnumber and i["pin"] == pin] # Find the user data that matches the account number and pin
        if userdata == False: # Check if the user data is empty
            print("Invalid account number or pin")
        else:
            print("You can only update your name, email and pin")
            print("Fill the details you want to update and leave the rest blank if you don't want to update them")

            newdata ={
                "name": input("Enter your new name: "),
                "email": input("Enter your new email: "),
                "pin": input("Enter your new pin: ")
            }
            if newdata["name"] == "":
                newdata["name"] = userdata[0]["name"]
            if newdata["email"] == "":
                newdata["email"] = userdata[0]["email"]
            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]["pin"]

            newdata["age"] = userdata[0]["age"]
            newdata["account_number"] = userdata[0]["account_number"]
            newdata["balance"] = userdata[0]["balance"]

            if type(newdata["pin"]) == str:
                newdata["pin"] = int(newdata["pin"])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update() # Update the database with the new details
            print("Details updated successfully")


    def Delete_Account(self):
        accnumber = input("Enter your account number: ") # Prompt the user for their account number
        pin = int(input("Enter your pin: ")) # Prompt the user for their pin
        
        userdata = [i for i in Bank.data if i["account_number"] == accnumber and i["pin"] == pin] # Find the user data that matches the account number and pin
        if userdata == False: # Check if the user data is empty
            print("Invalid account number or pin")

        else:
            check = input("Are you sure you want to delete your account? (y/n): ") # Prompt the user for confirmation
            if check == "y" or check == "Y":
                index = Bank.data.index(userdata[0]) # Get the index of the user data in the data list
                Bank.data.pop(index) # Remove the user data from the data list
                Bank.__update() # Update the database with the new data
                print("Account deleted successfully")
            else:
                print("Account deletion cancelled")



user = Bank() # Create an instance of the Bank class

print("Welcome to XYZ Bank") # Print a welcome message

# Now, we will display the menu options to the user and prompt them for their choice. Based on their choice, we will call the appropriate method from the Bank class.
print("Press 1 for Create Account")
print("Press 2 for Deposit Money")
print("Press 3 for Withdraw Money")
print("Press 4 for Show Details")
print("Press 5 for Update Details")
print("Press 6 for Delete Account") 


check = int(input("Enter your choice: ")) # Prompt the user for their choice

if check == 1:
    user.Create_Account() #Call the Create_Account method
if check == 2:
    user.Deposit_Money() #Call the Deposit_Money method
if check == 3:
    user.Withdraw_Money() #Call the Withdraw_Money method
if check == 4:
    user.Show_Details() #Call the Show_Details method
if check == 5:
    user.Update_Details() #Call the Update_Details method
if check == 6:
    user.Delete_Account() #Call the Delete_Account method

print("Thank you for using XYZ Bank") # Print a thank you message