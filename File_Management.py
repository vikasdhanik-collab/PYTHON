from pathlib import Path   #for taking path of the file
import os

def read_file():
    #to read the file which exists in the directory
    path= Path('')
    items= list(path.rglob('*')) #to get all the files and folders in the directory in list format
    for i,item in enumerate(items):
        print(i+1,":",item) #to print the files in the directory


def create_file():
    #to create a new file if it does not exist in the directory
    try:
        read_file()
        name= input("Enter the name of the file you want to create: ")
        p= Path(name)
        if not p.exists():       #to check if the file already exists or not
            with open(p,'w') as fs:
                date= input("Enter the data you want to write in the file: ")
                fs.write(date)   #to write the data in the file

            print("File created successfully.")
        else:
            print("File already exists.")

    except Exception as err:
        print(f"an error occurred: {err}")


def read_file_content():
    #to read the content of the file
    try:
        read_file()
        name= input("Enter the name of the file you want to read: ")
        p= Path(name)
        if p.exists() and p.is_file():       #to check if the file exists or not
            with open(p,'r') as fs:
                data= fs.read()   #to read the data in the file
                print("Content of the file:")
                print(data)
        else:
            print("File does not exist.")

    except Exception as err:
        print(f"an error occurred: {err}")


def update_file():
    #to update the content of the file
    try:
        read_file()
        name= input("Enter the name of the file you want to update: ")
        p= Path(name)
        if p.exists() and p.is_file():       #to check if the file exists or not
            print("Enter 1 for changing the name of the file.")
            print("Enter 2 for overwriting the content of the file.")
            print("Enter 3 for appending the content of the file.")
            res= int(input("Enter your choice: "))

            if res==1:
                new_name= input("Enter the new name of the file: ")
                p_new= Path(new_name)
                p.rename(p_new)   #to rename the file
                print("File name changed successfully.")

            elif res==2:
                with open(p,'w') as fs:
                    data= input("Enter the data you want to write in the file: ")
                    fs.write(data)   #to overwrite the data in the file
                print("File content overwritten successfully.")

            elif res==3:
                with open(p,'a') as fs:
                    data= input("Enter the data you want to append in the file: ")
                    fs.write(data)   #to append the data in the file
                print("File content appended successfully.")

        else:
            print("File does not exist.")

    except Exception as err:
        print(f"an error occurred: {err}")


def delete_file():
    #to delete the file
    try:
        read_file()
        name= input("Enter the name of the file you want to delete: ")
        p= Path(name)
        if p.exists() and p.is_file():       #to check if the file exists or not
            os.remove(p)   #to delete the file
            print("File deleted successfully.")
        else:
            print("File does not exist.")

    except Exception as err:
        print(f"an error occurred: {err}")





# now we will create a main body to call the above functions based on user input

print("Enter 1 for creating a file.")
print("Enter 2 for reading a file.")
print("Enter 3 for updating a file.")
print("Enter 4 for deleting a file.")

check= int(input("Enter your choice: "))

if check==1:
    create_file()   #to call the create_file function
elif check==2:
    read_file_content()  #to call the read_file_content function
elif check==3:
    update_file()  #to call the update_file function
elif check==4:
    delete_file()  #to call the delete_file function
