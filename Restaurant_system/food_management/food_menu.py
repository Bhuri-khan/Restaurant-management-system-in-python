
import uuid
import json
import datetime

class Add_food:
    def add_food(self):
        with open("Restaurant_system/database/food.json","r") as file:
            data=json.load(file)
      

    
        try:
            while True:
                uid=str(uuid.uuid4())[:4]
                category = input("Please Enter The category_name:")
                if len(category)<10:
                    if category.isalpha():
                        break
                        
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.datetime.now())}] [ERROR] - category - invalid your category \n")
                        print("Invalid Your Category")
                else:
                    with open("Restaurant_system/logs/errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - category -  Minimum 8 Character \n")
                    print("Invalid category")
                             
            while True:                 
                             
                             
    
                food_name = input("Please Enter The Food_name:")
                if len(food_name)<15:
                    if food_name.isalpha():
                        break
                        
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.datetime.now())}] [ERROR] - food_name - invalid your food_name \n")
                        print("Invalid Your Category")
                else:
                    with open("Restaurant_system/logs/errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - food_name -  Minimum 8 Character \n")
                    print("Invalid food_name")
                    
                    
            while True:        
                full_price= input("Enter full_Price: ")
                if len(full_price) > 0:
                    if full_price.isalnum():
                        break
                            
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.datetime.now())}] [ERROR] - full_price - invalid your full_price\n")
                        print("Invalid Your full_price")
                else:
                    with open("Restaurant_system/logs/errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - full_price -  Minimum 3 Character \n")
                    print("Invalid full_price")
            while True:            
                half_price= input("Enter half_price: ")
                if len(full_price) > 0:
                    if half_price.isalnum():
                        break
                            
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.datetime.now())}] [ERROR] - half_price - invalid your half_price\n")
                        print("Invalid Your half_price")
                else:
                    with open("Restaurant_system/logs/errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - half_price -  Minimum 3 Character \n")
                    print("Invalid half_price")

        except Exception as e:
            print("error ",e)
        date_time=datetime.datetime.now()
        food={
            "uid":uid,
            "category":category,
            "food_name":food_name,
            "full_price":full_price,
            "half_price":half_price,
            "date_time":str(date_time)
            
        }

        data.append(food)

        with open("Restaurant_system/database/food.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Food Added Successfully!")





import json
import datetime


class View_food:

    def view_food(self):

        try:
            with open("Restaurant_system/database/food.json", "r") as file:
                food_data = json.load(file)

            # Categories
            categories = {
                "1": "Breakfast",
                "2": "Lunch",
                "3": "Dinner",
                "4": "Desert",
                "5": "Drinks"
            }

            # First display complete menu
            print("\n")
            print("=" * 100)
            print("                    RESTAURANT MANAGEMENT SYSTEM")
            print("                         COMPLETE FOOD MENU")
            print("=" * 100)

            for category in categories.values():

                print("\n")
                print("-" * 100)
                print(f"                         {category.upper()} MENU")
                print("-" * 100)

                print(
                    "No.".ljust(8) +
                    "Food Name".ljust(40) +
                    "Half Size Price".ljust(25) +
                    "Full Size Price"
                )

                print("-" * 100)

                count = 0

                for item in food_data:

                    if item["category"].strip().lower() == category.lower():

                        count += 1

                        print(
                            str(count).ljust(8) +
                            item["food_name"].ljust(40) +
                            ("Rs. " + str(item["half_price"])).ljust(25) +
                            ("Rs. " + str(item["full_price"]))
                        )

                if count == 0:
                    print("No Food Items Available.")

            print("\n")
            print("=" * 100)


            while True:

                print("\n          SELECT FOOD CATEGORY")
                print("-" * 50)

                print("1. Breakfast")
                print("2. Lunch")
                print("3. Dinner")
                print("4. Desert")
                print("5. Drinks")
                print("6. Exit")

                print("-" * 50)

                choice = input("Enter Your Choice: ").strip()

                if choice == "6":
                    print("Thank You! Exit Successfully.")
                    break

                if choice not in categories:
                    print("Invalid Choice! Please Try Again.")
                    continue
                    

                selected_category = categories[choice]

                print("\n")
                print("=" * 100)
                print(f"                  {selected_category.upper()} MENU")
                print("=" * 100)

                print(
                    "No.".ljust(8) +
                    "Food Name".ljust(40) +
                    "Half Size Price".ljust(25) +
                    "Full Size Price"
                )

                print("-" * 100)

                count = 0

                for item in food_data:

                    if item["category"].strip().lower() == selected_category.lower():

                        count += 1

                        print(
                            str(count).ljust(8) +
                            item["food_name"].ljust(40) +
                            ("Rs. " + str(item["half_price"])).ljust(25) +
                            ("Rs. " + str(item["full_price"]))
                        )

                if count == 0:
                    print("No Food Items Available In This Category.")

                print("-" * 100)

        except FileNotFoundError:
            print("Food Data File Not Found!")

        except json.JSONDecodeError:
            print("Invalid JSON File!")

        except Exception as e:
            print("Error:", e)


class Update:
    def update(self):
        try:

            with open("Restaurant_system/database/food.json", "r") as file:
                data = json.load(file)

            while True:
                print("================================")
                print("--------- Update Menu ----------")
                print("================================")

                print("1. Category Update")
                print("2. Food Name Update")
                print("3. Price Update")
                print("4. Exit")

                choice = input("Enter Update Choice: ")

                if choice == "1":
                    old_name = input("Enter Old Category: ")

                    for i in data["foods"]:
                        if i["category"] == old_name:
                            new_name = input("Enter New Category: ")
                            i["category"] = new_name

                            with open("Restaurant_system/database/food.json", "w") as file:
                                json.dump(data, file, indent=4)

                            print("Category Update Successful")
                            break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - category -  category not match  \n")
                        print("Category Not Found")

                elif choice == "2":
                    old_name = input("Enter Old Food Name: ")

                    for i in data["foods"]:
                        if i["food_name"] == old_name:
                            new_name = input("Enter New Food Name: ")
                            i["food_name"] = new_name

                            with open("Restaurant_system/database/food.json", "w") as file:
                                json.dump(data, file, indent=4)

                            print("Food Name Update Successful")
                            break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - food_name -  food_name not match  \n")
                        print("Food Not Found")

                elif choice == "3":
                    full_price = input("Enter full_price: ")

                    for i in data["foods"]:
                        if i["full_price"] == full_price:
                            new_price = int(input("Enter New Price: "))
                            i["price"] = new_price

                            with open("Restaurant_system/database/food.json", "w") as file:
                                json.dump(data, file, indent=4)

                            print("Price Update Successful")
                            break
                    else:
                        with open("Restaurant_system/logs/errors.log",'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - full_price-  full_price not match  \n")
                        print("full_price Not Found")


                elif choice == "4":
                    print("Exit Successful")
                    break

                else:
                    print("Invalid Choice")
        except Exception as e:
            print("error",e)    
                
class delete:
    def delete(self):
        try:
            with open("Restaurant_system/database/food.json", "r") as file:
                data = json.load(file)
                while True:
                    name = input("Please enter the name to delete: ").strip()
                    if name.replace(" ",""):
                        break
                    else:
                        print("Invalid Your Name")

                for i in data:
                    if i["food_name"].lower() == name.lower():
                        data.remove(i)

                with open("Restaurant_system/database/food.json", "w") as file:
                    json.dump(data, file, indent=4)

                print("Contact deleted successfully!")
                return
                # else:
                #     print("data is not found ")
                    
        except Exception as e:
            print("error",e)            

def menu():
    while True:
        print("==================================================")
        print("*                FOOD MANAGEMENT                 *")
        print("==================================================")
        print("1.add_food")
        print("2.update_food")
        print("3.view_food")
        print("4 delete_food")
        choice=input("please enter the choice ")
        if choice=="1":
            ob=Add_food()
            ob.add_food()
        elif choice=="2":
            ob=Update()
            ob.update()
        elif choice=="3":
            ob=View_food()
            ob.view_food()
        elif choice=="4":
            ob=delete()
            ob.delete()
        else:
            print("exit ")

# ob=View_food()
# ob.view_food()
# ob=delete()
# ob.delete()
# ob=Add_food()
# ob.add_food()