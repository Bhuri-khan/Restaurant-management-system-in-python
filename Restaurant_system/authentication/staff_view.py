# import json

# class View:
#     def view(self):

#         with open("Restaurant_system/database/staff.json", "r") as file:
#             data = json.load(file)

#         name = input("Please enter the name: ")

#         found = False

#         for i in data:

#             if i["name"].lower() == name.lower():

#                 print("\n----- Staff Details -----")
#                 print("UID:", i["uid"])
#                 print("Name:", i["name"])
#                 print("Email:", i["email"])
#                 print("Password:", i["password"])
#                 print(data)

#                 found = True
#                 break

#         if not found:
#             print("Data is not found. Please enter the staff_signup first.")


# ob = View()
# ob.view()

import json

class View:
    def view(self):

        with open("Restaurant_system/database/staff.json", "r") as file:
            data = json.load(file)
        try:
            for i in data:
                print("\n----- Staff Details -----")
                print("Uid:", i["uid"])
                print("Name:", i["name"])
                print("Email:", i["email"])
                print("Password:", i["password"])
        except:
            print("Data is not found. Please enter the staff_signup first.")
