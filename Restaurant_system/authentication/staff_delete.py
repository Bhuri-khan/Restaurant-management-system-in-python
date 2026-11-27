import json

class Delete:
    def delete(self):
    
    
        with open("Restaurant_system/database/staff.json", "r") as file:
            data = json.load(file)

            name = input("Please enter the name to delete: ")

            for i in data:
                if i["name"].lower() == name.lower():
                    data.remove(i)

                with open("Restaurant_system/database/staff.json", "w") as file:
                
                    json.dump(data, file, indent=4)

                    print("Contact deleted successfully!")
                    return
            else:
                print("data is not found ")