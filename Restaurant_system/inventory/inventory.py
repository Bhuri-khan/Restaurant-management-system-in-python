import uuid
import json
from datetime import datetime

class Inventory:
    def add_inventory(self):
        with open("Restaurant_system/database/inventory.json",'r')as file:
            data=json.load(file)
        inventory_id=str(uuid.uuid4())[:4]
        while True:
            inventory_name=input("Enter Enter Inventory Name: ")
            if len(inventory_name)>6:
                    if inventory_name.isalpha():
                        break
                                    
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.now())}] [ERROR] - Inventory Name - invalid your name \n")
                        print("Invalid Your Name")
            else:
                with open("Restaurant_system/logs/errors.log",'a') as file:
                    file.write(f"[{str(datetime.now())}] [ERROR] - Inventory Name -  Minimum  Character \n")
                print("Invalid Inventory Name")
        while True:
            inventory_category=input("Enter Inventory Category: ")    
            if len(inventory_category)>6:
                if inventory_category.isalpha():
                    break              
                else:
                    with open("Restaurant_system/logs/error.log",'a') as file_name:
                        file_name.write(f"[{str(datetime.now())}] [ERROR] - Inventory category - invalid category \n")
                    print("Invalid Your Name")
            else:
                with open("Restaurant_system/logs/errors.log",'a') as file:
                    file.write(f"[{str(datetime.now())}] [ERROR] - Inventory category  -  Minimum  Character \n")
                print("Invalid Inventory category")
                
        while True:        
            inventory_unit=input("Enter Inventory Unit: ")
            if len(inventory_unit)>5:
                if inventory_unit.isalnum():
                    break
                else:
                     with open("Restaurant_system/logs/error.log",'a') as file_name:
                        file_name.write(f"[{str(datetime.now())}] [ERROR] - Inventory unit - invalid unit \n")
                        print("Invalid inventory unit")
            else:
                with open("Restaurant_system/logs/errors.log",'a') as file:
                    file.write(f"[{str(datetime.now())}] [ERROR] - Inventory unit  -  Minimum  Character \n")
                print("Invalid Inventory unit")
        while True:
            inventory_quantity = input("Enter Inventory Quantity: ")

            if inventory_quantity.isdigit(): 
                quantity = int(inventory_quantity)
                break
            else:
                print("Invalid Inventory Quantity")        
                
        while True:    
            inventory_price=input("Enter Inventory Price: ")
            if len(inventory_price)>5:
                if inventory_price.isdigit():
                    price=float(inventory_price)
                    break
                
                else:
                    with open("Restaurant_system/logs/error.log",'a') as file_name:
                        file_name.write(f"[{str(datetime.now())}] [ERROR] - Inventory price - invalid price \n")
                    print("Invalid inventory price")
            else:
                with open("Restaurant_system/logs/errors.log",'a') as file:
                    file.write(f"[{str(datetime.now())}] [ERROR] - Inventory price  -  Minimum  Character \n")
                print("Invalid Inventory price")
                    
                  
                        
            inventory_time=datetime.now()
            inventory_data={
                "inventory_id":inventory_id,
                "inventory_name":inventory_name,
                "inventory_catetory":inventory_category,
                "inventory_unit":inventory_unit,
                "inventory_price":price,
                "quantity_inventory":quantity,
                "inventory_time":str(inventory_time)
            }
            data.append(inventory_data)
            with open("Restaurant_system/database/inventory.json",'w') as file:
                json.dump(data,file,indent=4)
            print("Data Add Successful")


    def view_inventory(self):

        try:
            with open("Restaurant_system/database/inventory.json",'r') as file:
                data=json.load(file)
            Inventory_count=0

            print("==============================================================================================================")
            print("*                                                View Inventory                                               *")
            print("==============================================================================================================\n")

            print("s.no      Inventory ID       Inventory Name       Inventory Unit        Inventory Price       Inventory Category")
            print("----------------------------------------------------------------------------------------------------------------")

            for inventory in data:

                Inventory_count+=1

                print(
                    str(Inventory_count).ljust(10),
                    inventory["inventory_id"].ljust(20),
                    inventory["inventory_name"].ljust(20),
                    str(inventory["inventory_unit"]).ljust(20),
                    str(inventory["inventory_price"]).ljust(20),
                    inventory["inventory_catetory"]
                )

            print("____________________________________________________________________________________________________________")

            if Inventory_count==0:

                with open("Restaurant_system/logs/error.log",'a') as table_error:
                    table_error.write(f"[{str(datetime.now())}] [ERROR] - View Inventory - inventory.json: Inventory Data is not found\n")
                print("Inventory Data is not found")
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log",'a') as veiw_table:
                veiw_table.write(f"[{str(datetime.now())}] [ERROR] - View Inventory - inventory.json: File is not found\n")

            print("Data is not Found")
            return

        except json.JSONDecodeError:

            with open("Restaurant_system/logs/error.log",'a') as error:
                error.write(f"[{str(datetime.now())}] [ERROR] - View Inventory - Invalid JSON Format\n")

            print("Invalid JSON Format")
            return

    def update_inventory(self):
        try:

            with open("Restaurant_system/database/inventory.json", "r") as file:
                data = json.load(file)

            while True:
                print("=====================================")
                print("------------ Update Menu ------------")
                print("=====================================")

                print("1. inventory Name Update")
                print("2. inventory unit Update")
                print("3. inventory price update ")
                print("4. inventory category update")
                print("5. Exit")
                choice = input("Enter Update Choice: ")

                if choice == "1":
                    old_inventory_name = input("Enter Old Inventory name: ")

                    for i in data["inventory"]:
                        if i["Inventory_name"] == old_inventory_name:
                            new_inventory_name = input("Enter New inventory name: ")
                            i["inventory"] = new_inventory_name

                            with open("Restaurant_system/database/inventory.json", "w") as file:
                                json.dump(data, file, indent=4)
                            print("Category Update Successful")
                            break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - inventory -  inventory name  not match  \n")
                        print("inventory name Not Found")

                elif choice == "2":
                    old_inventory_unit = input("Enter Old Inventory unit: ")

                    for i in data["inventory"]:
                        if i["inventory_unit"] == old_inventory_unit:
                            new_inventory_unit = input("Enter New Inventory unit ")
                            i["inventory_unit"] = new_inventory_unit

                            with open("Restaurant_system/database/inventory.json", "w") as file:
                                json.dump(data, file, indent=4)
                            print("Food Name Update Successful")
                            break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - inventory unit -  inventory unit  not match  \n")
                        print("inventiry  Not Found")
                elif choice == "3":
                    inventory_price = input("Enter old inventory price: ")
                    for i in data["inventory"]:
                        if i["inventory_price"] == inventory_price:
                            new_inventory_price = float(input("Enter New Price: "))
                            i["inventory_price"] = new_inventory_price
                            with open("Restaurant_system/database/inventory.json", "w") as file:
                                json.dump(data, file, indent=4)
                            print("inventory Price Update Successful")
                            break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.now())}] [ERROR] - inventory_price -inventory_price not match  \n")
                        print("inventory_price Not Found")
                elif choice == "4":
                    inventory_category = input("Enter old inventory category: ")
                    for i in data["inventory"]:
                        if i["inventory_category"] == inventory_category:
                            new_inventory_category = input("Enter New inventory category: ")
                            i["inventory_category"] = new_inventory_category
                            with open("Restaurant_system/database/inventory.json", "w") as file:
                                json.dump(data, file, indent=4)
                                print("inventory category Update Successful")
                                break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.now())}] [ERROR] - inventory_category -inventory_category not match  \n")
                        print("inventory_category Not Found")
                elif choice == "5":
                    print("Exit Successful")
                    break

                else:
                    print("Invalid Choice")
        except Exception as e:
            print("error",e)        
    def delete_inventory(self):

        try:
            with open("Restaurant_system/database/inventory.json", "r") as file:
                data = json.load(file)

            while True:
                inventory_name = input("Please enter the name to delete: ").strip()

                if len(inventory_name) > 0:
                    break
                else:
                    print("Invalid Your Name")

            for i in data:
                if i["inventory_name"].lower() == inventory_name.lower():
                    data.remove(i)
                    with open("Restaurant_system/database/inventory.json", "w") as file:
                        json.dump(data, file, indent=4)

                    with open("Restaurant_system/logs/error.log", "a") as file:
                        file.write(f"[{str(datetime.now())}] [ERROR] - Delete Inventory - Inventory Delete Successful\n")

                    print("Inventory Deleted Successfully!")
                    return
            else:
                with open("Restaurant_system/logs/error.log", "a") as file:
                    file.write(f"[{str(datetime.now())}] [ERROR] - Delete Inventory - Inventory Data is not found\n")
                print("Inventory Data is not found")
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log", "a") as file:
                file.write(f"[{str(datetime.now())}] [ERROR] - Delete Inventory - File is not found\n")
            print("Data is not found")
        except json.JSONDecodeError:
            print("Invalid JSON Format")
        except Exception as e:
            print("Error:", e)
            
    def availabal_inventory(self):
       


        try:
            with open("Restaurant_system/database/inventory.json", "r") as file:
                data = json.load(file)

            print("=============================================================================================")
            print("*                                 INVENTORY STOCK AVAILABLE                                 *")
            print("=============================================================================================")

            print(
                "S.No".ljust(8),
                "Inventory Name".ljust(20),
                "Quantity".ljust(12),
                "Unit".ljust(12),
                "Status"
            )
            print("---------------------------------------------------------------------------------------------")
            inventory_count = 0
            for inventory in data:
                inventory_count += 1
                quantity = inventory.get("inventory_quantity", 0)
                if quantity > 10:
                    status = "Available"
                elif quantity > 0:
                    status = "Low Stock"
                else:
                    status = "Out of Stock"
                print(
                    str(inventory_count).ljust(8),
                    inventory["inventory_name"].ljust(20),
                    str(quantity).ljust(12),
                    inventory["inventory_unit"].ljust(12),
                    status
                )
            print("---------------------------------------------------------------------------------------------")
            if inventory_count == 0:
                print("Inventory Data is not available")
            print("Total Inventory:", inventory_count)
        except FileNotFoundError:
            print("Inventory File Not Found")
        except json.JSONDecodeError:
            print("Invalid JSON Format")
        except Exception as e:
            print("Error:", e)
            print(" data is not available ")
            
    def inventory_menu(self):
        print("==================================================")
        print("                   Inventory Menu                 ")
        print("==================================================")
        while True:
            print("1. Add Inventory")
            print("2. View Inventory")
            print("3. Update Inventory")
            print("4. availaleble inventory stock")
            print("5. Delete Inventory")
            print("6. Back")
            choice=input("Enter Your Inventory Choice: ")
            if choice=="1":
                self.add_inventory()
            elif choice=="2":
                self.view_inventory()
            elif choice=="3":
                self.update_inventory()
            elif choice=="4":
                self.availabal_inventory()
            elif choice=="5":
                self.delete_inventory()
            elif choice=="6":    
                print("Back Successful")
                break
            else:
                print("Invalid Your Inventory Choice")
# obj=Inventory()
# obj.add_inventory()
# obj.view_inventory()
# ob=Inventory()
# ob.availabal_inventory()