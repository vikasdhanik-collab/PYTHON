#We will be creating an Contact Book App where we can create,view,update,delete and also can see total no of contact.

import json # Import the json module for working with JSON data.
from pathlib import Path

class Contact:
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
    def update(cls): 
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(Contact.data))


    def Create_Contact(self):
        info={
            "Name":input("Enter the name:"),
            "Age":int(input("Enter the age:")),
            "Email":input("Enter the email:"),
            "num":int(input("Enter the mobile number:"))
        }
        if len(str(info["num"])) != 10:
            print("Enter valid number")
        else:
            Contact.data.append(info)
            Contact.update()
            print("Contact added succesfully.")
            



    def View_Contact(self):
        nam=input("Enter the name you want to See:")

        info=[i for i in Contact.data if i["Name"] == nam]
        if info == False: # Check if the info is empty
            print("Invalid Name")
        else:
            print(f"All name with {nam} contact details are:")
            for i in info:
                for j in i:
                    print(f"{j}:{i[j]}")

    def Update_Contact(self):
        nam=input("Enter the name you want to See:")
        
        info=[i for i in Contact.data if i["Name"] == nam]
        if info == False: # Check if the info is empty
            print("Invalid Name")
        else:
            print("Fill the details you want to update and leave the rest blank if you don't want to update them")
            newdata ={
                    "Name": input("Enter your new name: "),
                    "Age": input("Enter your new age: "),
                    "Email": input("Enter your new email: "),
                    "num": input("Enter your new mobile number: ")
                    }
            if newdata["Name"] == "":
                newdata["Name"] = info[0]["Name"]
            if newdata["Email"] == "":
                newdata["Email"] = info[0]["Email"]
            if newdata["Age"] == "":
                newdata["Age"] = info[0]["Age"]
            if newdata["num"] == "":
                newdata["num"] = info[0]["num"]
            if type(newdata["Age"]) == str:
                newdata["Age"] = int(newdata["Age"])
            if type(newdata["num"]) == str:
                newdata["num"] = int(newdata["num"])

            for i in newdata:
                if newdata[i] == info[0][i]:
                    continue
                else:
                    info[0][i] = newdata[i]
            
            Contact.update() # Update the database with the new details
            print("Details updated successfully")

    def Delete_Contact(self):
        nam=input("Enter the name you want to See:")
    
        info=[i for i in Contact.data if i["Name"] == nam]
        if info == False: # Check if the info is empty
            print("Invalid Name")
        else:
            check = input("Are you sure you want to delete contact? (y/n): ") 
            if check == "y" or check == "Y":
                index = Contact.data.index(info[0]) 
                Contact.data.pop(index) 
                Contact.update() 
                print("Account deleted successfully")
            else:
                print("Account deletion cancelled")

    def Count_Contact(self):
        print("Total number of contact are :",len(Contact.data))

            

#Menu to take input for user



user=Contact()
while True:
    print("\nCONTACT BOOK APP\n")
    print("1.Create Contact")
    print("2.View Contact")
    print("3.Update Contact")
    print("4.Delete Contact")
    print("5.Count Contact")
    print("6. EXIT")


    choice=int(input("Enter your choice:"))

    if choice == 1:
        user.Create_Contact()

    elif choice == 2:
        user.View_Contact()
    elif choice == 3:
        user.Update_Contact()
    elif choice == 4:
        user.Delete_Contact()
    elif choice == 5:
        user.Count_Contact()
    elif choice == 6:
        break
