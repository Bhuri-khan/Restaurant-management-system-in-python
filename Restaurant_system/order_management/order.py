
import json
import uuid
from datetime import datetime


class Order_management:
    def new_order(self):
        try:
            with open("Restaurant_system/database/food.json", 'r') as food_file:
                food_data = json.load(food_file)

            print("============================================================================================================")
            print("*                                               View Food                                                  *")
            print("============================================================================================================\n")
            categories = []
            for food in food_data:
                category = food["category"].strip().title()
                if category == "Breakfst":
                    category = "Breakfast"
                if category not in categories:
                    categories.append(category)
            for category in categories:

                count = 0

                print(f"\n                                            ||-+-{category}-+-||")
                print("------------------------------------------------------------------------------------------------------------")
                print("Food Name                                    Half Price                                 Full Price")
                print("------------------------------------------------------------------------------------------------------------")
                for food in food_data:
                    food_category = food["category"].strip().title()
                    if food_category == "Breakfst":
                        food_category = "Breakfast"
                    if food_category == category:
                        count += 1
                        print(
                            str(count).ljust(3) +
                            food["food_name"].strip().ljust(46),
                            ("₹" + str(food["half_price"])).ljust(48),
                            ("₹" + str(food["full_price"]))
                        )

                print("____________________________________________________________________________________________________________")
            customer_id = str(uuid.uuid4())[:8]
            while True:
                customer_name = input("Enter Customer Name: ").strip()
                if len(customer_name) > 2 and customer_name.replace(" ", "").isalpha():
                    break
                print("Enter Valid Customer Name (Minimum 3 Alphabets)")
                with open("Restaurant_system/logs/error.log", 'a') as log:
                    log.write(f"[{datetime.now()}] [ERROR] - Invalid Customer Name\n")
            try:
                with open("Restaurant_system/database/table.json", 'r') as file:
                    table_data = json.load(file)
            except FileNotFoundError:
                print("Table Data Not Found")
                return
            try:
                with open("Restaurant_system/database/order.json", 'r') as file:
                    content = file.read().strip()
                    orders = json.loads(content) if content else []

            except FileNotFoundError:
                orders = []
            if not isinstance(orders, list):
                raise ValueError("Invalid Order JSON Structure")
            booked_tables = []
            for order in orders:

                if order["order_status"].strip().lower() in ["pending", "confirmed", "preparing"]:
                    booked_tables.append(order["table_id"])

            available_tables = []

            print("\n============================================================")
            print("                    AVAILABLE TABLES")
            print("============================================================")

            for category, tables in table_data.items():

                print(f"\n                  {category}")
                print("------------------------------------------------------------")
                print("Table ID                  Status")
                print("------------------------------------------------------------")

                for table in tables:
                    table_id = table["table_id"]
                    if table_id in booked_tables:
                        status = "Booked"
                    else:
                        status = "Available"
                        available_tables.append(table_id)

                    print(f"{table_id:<26}{status}")
            print("============================================================")
            if not available_tables:
                print("Sorry! No Tables Available.")
                with open("Restaurant_system/logs/error.log", 'a') as log:
                    log.write(f"[{datetime.now()}] [ERROR] - No Tables Available\n")
                return
            while True:
                table_id = input("\nEnter Available Table ID: ").strip()
                if table_id in available_tables:
                    break
                print("Invalid Table ID! Please Select Available Table.")
                with open("Restaurant_system/logs/error.log", 'a') as log:
                    log.write(f"[{datetime.now()}] [ERROR] - Invalid Table ID\n")
            
            order_items = []
            total_amount = 0
            while True:

                while True:
                    category = input("Enter Food Category (Breakfast/Lunch/Dinner/Dessert/Drinks): ").strip().title()
                    if category == "Breakfst":
                        category = "Breakfast"
                    if category == "Desert":
                        category = "Dessert"
                    category_data = []
                    for food in food_data:
                        food_category = food["category"].strip().title()

                        if food_category == "Breakfst":
                            food_category = "Breakfast"
                        if food_category == "Desert":
                            food_category = "Dessert"
                        if food_category == category:
                            category_data.append(food)
                    if category_data:
                        break
                    print("Invalid Food Category")
                while True:
                    food_name = input("Enter Food Name: ").strip()
                    if len(food_name) > 2 and food_name.replace(" ", "").replace("_", "").isalpha():
                        break
                    print("Invalid Food Name")
                food = None
                for item in category_data:
                    if item["food_name"].strip().lower() == food_name.lower():
                        food = item
                        break
                if food is None:
                    print("Food Not Found")
                    continue

                print("\n============================================================")
                print("*                         Food Price                       *")
                print("============================================================")
                print("1. Half Price")
                print("2. Full Price")

                food_size_choice = input("Enter Food Size Choice: ").strip()

                if food_size_choice == "1":
                    price = float(food["half_price"])
                    size = "Half Price"
                elif food_size_choice == "2":
                    price = float(food["full_price"])
                    size = "Full Price"
                else:

                    print("Invalid Food Size Choice")
                    continue
                while True:
                    try:
                        quantity = int(input("Enter Quantity: "))
                        if quantity > 0:
                            break
                        print("Quantity Must Be Greater Than Zero")
                    except ValueError:
                        print("Integer Value Only")
                food_total = price * quantity
                order_items.append({

                    "category": category,
                    "food_name": food["food_name"].strip(),
                    "size": size,
                    "price": price,
                    "quantity": quantity,
                    "total_amount": food_total
                })

                total_amount += food_total

                print("\nFood Added Successfully")
                print("Food Total: ₹" + str(food_total))

                while True:

                    food_selection = input("Do you want to add more food? (yes/no): ").strip().lower()
                    if food_selection == "yes":
                        break
                    elif food_selection == "no":
                        break
                    print("Please Enter Yes or No")
                if food_selection == "no":
                    break
            if not order_items:
                print("No Food Selected")
                return
            order_id = str(uuid.uuid4())[:8].upper()
            current_datetime = datetime.now()

            date = current_datetime.strftime("%d-%m-%Y")
            time = current_datetime.strftime("%I:%M:%S %p")
            order = {
                "order_id": order_id,
                "customer_id": customer_id,
                "customer_name": customer_name,
                "table_id": table_id,
                "order_items": order_items,
                "total_amount": total_amount,
                "payment_method": "Pending",
                "payment_status": "Pending",
                "order_status": "Pending",
                "date": date,
                "time": time
            }
            orders.append(order)
            with open("Restaurant_system/database/order.json", 'w') as order_file:
                json.dump(orders, order_file, indent=4)
            for category, tables in table_data.items():
                for table in tables:
                    if table["table_id"] == table_id:
                        table["status"] = "Booked"
                        break
            with open("Restaurant_system/database/table.json", 'w') as status:
                json.dump(table_data, status, indent=4)
            with open("Restaurant_system/logs/error.log", 'a') as log:

                log.write(f"[{datetime.now()}] [ERROR] - Order Create Successful - {order_id}\n")
            print("\n============================================================")
            print("                 ORDER CREATE SUCCESSFUL")
            print("============================================================")

            print("Order ID      :", order_id)
            print("Customer ID   :", customer_id)
            print("Customer Name :", customer_name)
            print("Table ID      :", table_id)
            print("Total Amount  : ₹", total_amount)
            print("Order Status  : Pending")
            print("Date          :", date)
            print("Time          :", time)

            print("============================================================")
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log", 'a') as log:
                log.write(f"[{datetime.now()}] [ERROR] - Required File Not Found\n")
            print("Data File Not Found")

        except json.JSONDecodeError:

            with open("Restaurant_system/logs/error.log", 'a') as log:
                log.write(f"[{datetime.now()}] [ERROR] - Invalid JSON Format\n")
                
            print("JSON File Format Is Invalid")
        except KeyError as error:

            with open("Restaurant_system/logs/error.log", 'a') as log:
                log.write(f"[{datetime.now()}] [ERROR] - Missing Key: {error}\n")

            print("Required Data Missing:", error)
        except Exception as error:
            with open("Restaurant_system/logs/error.log", 'a') as log:
                log.write(f"[{datetime.now()}] [ERROR] - {error}\n")
            print("Error:", error)
    def view_order(self):
        try:
            with open("Restaurant_system/database/order.json", 'r') as file:
                content = file.read().strip()
                view_order_data = json.loads(content) if content else []

            user = 0

            for order in view_order_data:
                user += 1

                print("============================================================")
                print(f"*                    View Order {user}                    *")
                print("============================================================")

                print("Order ID         : ", order["order_id"])
                print("Customer ID      : ", order["customer_id"])
                print("Customer Name    : ", order["customer_name"])
                print("Table ID         : ", order["table_id"])

                for item in order["order_items"]:
                    print("Category         : ", item["category"])
                    print("Food Name        : ", item["food_name"])
                    print("Size             : ", item["size"])
                    print("Price            : ₹", item["price"])
                    print("Quantity         : ", item["quantity"])
                    print("Total Amount     : ₹", item["total_amount"])

                print("Grand Total      : ₹", order["total_amount"])
                print("Order Status     : ", order["order_status"])
                print("Date             : ", order["date"])
                print("Time             : ", order["time"])
                print("________________________________________________________")

            if user == 0:
                print("Data is Not Found")

        except FileNotFoundError:
            print("Data is Not Found")

        except json.JSONDecodeError:
            print("Order JSON Format is Invalid")

    def cancel_order(self):
        try:
            with open("Restaurant_system/database/order.json", 'r') as cancel:
                content = cancel.read().strip()
                cancel_data = json.loads(content) if content else []

            if not cancel_data:
                print("Order Data is Not Found")
                return

            order_id = input("Enter Order ID: ").strip()

            selected_order = None

            for order in cancel_data:
                if order["order_id"].lower() == order_id.lower():
                    selected_order = order
                    break

            if selected_order is None:
                print("Order Not Found")
                return

            if selected_order["order_status"] == "Pending":
                selected_order["order_status"] = "Cancelled"

                
                with open("Restaurant_system/database/order.json", 'w') as file:
                    json.dump(cancel_data, file, indent=4)

                
                with open("Restaurant_system/database/table.json", 'r') as file:
                    table_data = json.load(file)

                for category, tables in table_data.items():
                    for table in tables:
                        if table["table_id"] == selected_order["table_id"]:
                            table["status"] = "Available"
                            break

                with open("Restaurant_system/database/table.json", 'w') as file:
                    json.dump(table_data, file, indent=4)

                print("Order Cancel Successful")
            else:
                print("Order Cannot Be Cancelled")
        except FileNotFoundError:
            print("Data is Not Found")
        except json.JSONDecodeError:
            print("JSON File Format is Invalid")


    def order_history(self):
        try:
            with open("Restaurant_system/database/order.json", 'r') as history:
                content = history.read().strip()
                order_history_data = json.loads(content) if content else []
            if not order_history_data:
                print("Order Data is Not Found")
                return
            user = 0

            for order in order_history_data:
                user += 1

                print("============================================================")
                print(f"*                    Order {user}                    *")
                print("============================================================")

                print("Order ID         : ", order["order_id"])
                print("Customer ID      : ", order["customer_id"])
                print("Customer Name    : ", order["customer_name"])
                print("Table ID         : ", order["table_id"])

                for item in order["order_items"]:
                    print("Category         : ", item["category"])
                    print("Food Name        : ", item["food_name"])
                    print("Size             : ", item["size"])
                    print("Price            : ₹", item["price"])
                    print("Quantity         : ", item["quantity"])
                    print("Total Amount     : ₹", item["total_amount"])

                print("Grand Total      : ₹", order["total_amount"])
                print("Payment Method   : ", order["payment_method"])
                print("Payment Status   : ", order["payment_status"])
                print("Order Status     : ", order["order_status"])
                print("Date             : ", order["date"])
                print("Time             : ", order["time"])

                print("________________________________________________________")

        except FileNotFoundError:
            print("Data is Not Found")
        except json.JSONDecodeError:
            print("Order JSON Format is Invalid")


class Order_Menu(Order_management):
    def order_menu(self):
        while True:
            print("================================================")
            print("                   Order Menu                   ")
            print("================================================")
            print("1. New Order")
            print("2. View Order")
            print("3. Cancel Order")
            print("4. Order History")
            print("5. Back")
            choice=input("Enter Your Order Choice: ")
            if choice=="1":
                ob=Order_Menu()
                ob.new_order()
            elif choice=="2":
                ob.view_order()
            elif choice=="3":
                ob.cancel_order()
            elif choice=="4":
                ob.order_history()
            elif choice=="5":
                print("Back Successful")
                break
            else:
                print("Invalid Your Order Choice")
            



# ob = Order_management()
# ob.new_order()

# ob.new_order()
# ob.view_order()
# ob.order_history()
# ob.cancel_order()
