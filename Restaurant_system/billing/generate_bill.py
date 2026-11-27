import json
from datetime import datetime

class Billing:
        
    def generate_bill(self):
        try:
            with open("Restaurant_system/database/orders.json", 'r') as file:
                order_data = json.load(file)
            print("\n=========================================================")
            print("                     Generate Bill                       ")
            print("=========================================================")

            bill_data = []
            customer_name = input("Enter Customer Name: ")
            table_id = input("Enter Table ID: ")

            bill_id = "BILL" + str(datetime.now().strftime("%Y%m%d%H%M%S"))
            total_amount = 0

            for order in order_data:
                if (order["customer_name"] == customer_name and
                    str(order["table_id"]) == str(table_id)):
                    for item in order["order_items"]:
                        print("\n=========================================================")
                        print("                     Order Details                       ")
                        print("=========================================================")

                        print("Food Name       : ", item["food_name"])
                        print("Category        : ", item["category"])
                        print("Full Price      : ₹", item["full_price"])
                        print("Half Price      : ₹", item["half_price"])

                        print("1. Full Price")
                        print("2. Half Price")

                        choice = input("Enter Your Choice: ")

                        if choice == "1":
                            price = item["full_price"]
                        elif choice == "2":
                            price = item["half_price"]
                        else:
                            print("Invalid Choice")
                            return

                        quantity = int(input("Enter Quantity: "))
                        item_total = price * quantity
                        total_amount += item_total
                        bill_data.append({
                            "category": item["category"],
                            "food_name": item["food_name"],
                            "price": price,
                            "quantity": quantity,
                            "total_amount": item_total
                        })

            if len(bill_data) == 0:
                print("Order Data is not found")
                return

            discount = float(input("Enter Discount (%): "))
            discount_amount = total_amount * discount / 100
            amount_after_discount = total_amount - discount_amount
            gst = 5
            gst_amount = amount_after_discount * gst / 100
            grand_total = amount_after_discount + gst_amount

            print("\n=========================================================")
            print("                      Generate Bill                      ")
            print("=========================================================")

            print("Bill ID          : ", bill_id)
            print("Customer Name    : ", customer_name)
            print("Table ID         : ", table_id)

            for item in bill_data:
                print("Food Name        : ", item["food_name"])
                print("Price            : ₹", item["price"])
                print("Quantity         : ", item["quantity"])
                print("Total Amount     : ₹", item["total_amount"])

            print("---------------------------------------------------------")
            print("Total Amount     : ₹", total_amount)
            print("Discount         : ", discount, "%")
            print("Discount Amount  : ₹", discount_amount)
            print("GST              : ", gst, "%")
            print("GST Amount       : ₹", gst_amount)
            print("Grand Total      : ₹", round(grand_total, 2))

            print("---------------------------------------------------------")

            print("1. Cash")
            print("2. Phone Pay")
            print("3. UPI")

            payment_choice = input("Enter Payment Method: ")

            if payment_choice == "1":
                payment_method = "Cash"
            elif payment_choice == "2":
                payment_method = "Phone Pay"
            elif payment_choice == "3":
                payment_method = "UPI"
            else:
                print("Invalid Payment Method")
                return

            payment_status = "Complete"

            bill = {
                "bill_id": bill_id,
                "customer_name": customer_name,
                "table_id": table_id,
                "order_items": bill_data,
                "total_amount": round(grand_total, 2),
                "discount": discount,
                "gst": gst,
                "payment_method": payment_method,
                "payment_status": payment_status,
                "date": datetime.now().strftime("%d-%m-%Y"),
                "time": datetime.now().strftime("%H:%M:%S")
            }

            try:
                    with open("Restaurant_system/database/billing.json", 'r') as file:
                        billing_data = json.load(file)
            except FileNotFoundError:
                billing_data = []

                billing_data.append(bill)

                with open("Restaurant_system/database/billing.json", 'w') as file:
                    json.dump(billing_data, file, indent=4)

                    print("\nBill Generate Successful")

                with open("Restaurant_system/logs/error.log", 'a') as log:
                    log.write(f"[{str(datetime.now())}] [INFO] - Generate Bill - Bill Generate Successful\n")
                                    
                    

        except FileNotFoundError:
            print("Order Data File is not found")

        except ValueError:
            print("Invalid Input")


    def view_bills(self):
        try:
            with open("Restaurant_system/database/billing.json",'r') as file:
                data=json.load(file)
                print("\n=========================================================")
                print("                     View All Bill                       ")
                print("=========================================================")
                count=0
                for bill in data:
                    count+=1
                    # print("Bill ID          : ",bill["bill_id"])
                    print("Customer Name    : ",bill["customer_name"])
                    print("Table ID         : ",bill["table_id"])
                    for item in bill["order_items"]:
                        print("Category         : ", item["category"])
                        print("Food Name        : ", item["food_name"])
                        print("fullprice        : ","₹" + str(item["price"]))
                        print("half_Price       : ", "₹" + str(item["price"]))
                        print("Quantity         : ", item["quantity"])
                        print("Total Amount     : ", "₹" + str(item["total_amount"]))
                        print("Discount         : ",str(bill["discount"]) + "%")
                        print("GST              : ", bill["gst"])
                    print("Grand Total      : ", "₹" + str(bill["total_amount"]))
                    print("Payment Status   : ",bill["payment_status"])
                    print("Date             : ",bill["date"])
                    print("Time             : ",bill["time"])
                    print("________________________________________________________")
                if count==0:
                    with open("Restaurant_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.now())}] [ERROR] - View Bills - billing.json: Bill Data is not found\n")
                    print("Bill Data is not found")
        except FileNotFoundError:
                with open("Restaurant_system/logs/error.log",'a') as view_error:
                    view_error.write(f"[{str(datetime.now())}] [ERROR] - View All Bills - billing.json: File is not found\n")
                print("Data is not found")
                return
        
        
    def search_bill(self):
        try:
            with open("Restaurant_system/database/billing.json",'r') as search_bill_file:
                search_bill_data=json.load(search_bill_file)
                print("\n=========================================================")
                print("                      Search  Bill                       ")
                print("=========================================================")
                count=0
                customer_name=input("enter the customer_name: ")
                # bill_id=input("Enter Bill ID: ")
                for search in search_bill_data:
                    if search["customer_name"]==customer_name:
                    # if search["bill_id"]==bill_id:
                        count+=1
                        print("Bill ID         : ",search["bill_id"])
                        print("Customer Name   : ",search["customer_name"])
                        print("Table ID        : ",search["table_id"])
                        for item in search["order_items"]:
                            print("Category         : ", item["category"])
                            print("Food Name        : ", item["food_name"])
                            print("Price            : ", "₹" + str(item["price"]))
                            print("Quantity         : ", item["quantity"])
                            print("Total Amount     : ", "₹" + str(item["total_amount"]))
                            print("Discount         : ",str(search["discount"]) + "%")
                            print("GST              : ", search["gst"])
                        print("Grand Total      : ", "₹" + str(search["total_amount"]))
                        print("Payment Method  : ", search.get("payment_method", "Not Available"))
                        print("Payment Status  : ", search.get("payment_status", "Not Available"))
                        print("Date            : ",search["date"])
                        print("Time            : ",search["time"])
                        print("________________________________________________________")
                if count==0:
                    with open("Restaurant_system/logs/error.log",'a') as search_bill_error:
                        search_bill_error.write(f"[{str(datetime.now())}] [ERROR] - Search Bill - Bill Data is not found\n")
                    print("Bill Data is not found")
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log",'a') as search_error:
                search_error.write(f"[{str(datetime.now())}] [ERROR] - Search Bill - bill.json: File is not found\n")
            print("Data is not found")
            return
    def update_bill(self):
        try:
            with open("Restaurant_system/database/billing.json",'r') as file:
                data=json.load(file)
                print("\n=========================================================")
                print("                      Update  Bill                       ")
                print("=========================================================")
                count=0
                while True:
                    # bill_id=input("Enter Bill ID: ")
                    Customer_name=input("enter the customer_name")
                    
                    if Customer_name.isalpha():
                        break
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file:
                            file.write(f"[{str(datetime.now())}] [ERROR] - Update customer_name - customer_name - Alpha Value Only\n")
                        print("Alpha Value Only")
                for update in data:
                    if update["customer_name"]==Customer_name:
                        count+=1
                        print("=========================================================")
                        print("                      Update  Menu                       ")
                        print("=========================================================")
                        print("1. Payment Method")
                        print("2. Payment Status")
                        print("3. Back")
                        print("4. Exit")
                        update_choice=input("Enter Your Update Choice: ")
                        if update_choice=="1":
                            print("=========================================================")
                            print("                 Update Payment Method                   ")
                            print("=========================================================")
                            print("1. Cash")
                            print("2. Phone Pay")
                            print("3. UPI")
                            update_payment_method_choice=input("Enter Update Payment Method Choice: ")
                            if update_payment_method_choice=="1":
                                update["payment_method"]="Cash"
                                with open("Restaurant_system/database/billing.json",'w') as cash:
                                    json.dump(data,cash,indent=4)
                                with open("Restaurant_system/logs/error.log",'a') as update_cash_error:
                                    update_cash_error.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Cash Payment Method Update Successful\n")
                                print("Cash Payment Method Update Successful")
                            elif update_payment_method_choice=="2":
                                update["payment_method"]="Phone Pay"
                                with open("Restaurant_system/database/billing.json",'w') as phone_pay:
                                    json.dump(data,phone_pay,indent=4)
                                with open("Restaurant_system/logs/error.log",'a') as update_phone_pay_error:
                                    update_phone_pay_error.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Phone Pay Payment Method Update Successful\n")
                                print("Phone Pay Payment Method Update Successful")
                            elif update_payment_method_choice=="3":
                                update["payment_method"]="UPI"
                                with open("Restaurant_system/database/billing.json",'w') as upi:
                                    json.dump(data,upi,indent=4)
                                with open("Restaurant_system/logs/error.log",'a') as update_cash_upi:
                                    update_cash_upi.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - UPI Payment Method Update Successful\n")
                                print("UPI Payment Method Update Successful")
                            else:
                                print("Invalid Your Update Payment Method Choice: ")
                        elif update_choice=="2":
                            print("=========================================================")
                            print("                 Update Payment Status                   ")
                            print("=========================================================")
                            print("1. Complete")
                            print("2. Pending")
                            print("3. Cancelled")
                            update_payment_status_choice=input("Enter Update Payment Status Choice: ")
                            if update_payment_status_choice=="1":
                                update["payment_status"]="Complete"
                                with open("Restaurant_system/database/billing.json",'w') as complete:
                                    json.dump(data,complete,indent=4)
                                with open("Restaurant_system/logs/error.log",'a') as complete_error:
                                    complete_error.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Payment Status Complete Update Successful\n")
                                print("Payment Status Complete Update Sucessfull")
                            elif update_payment_status_choice=="2":
                                update["payment_status"]="Pending"
                                with open("Restaurant_system/database/billing.json",'w') as pending:
                                    json.dump(data,pending,indent=4)
                                with open("Restaurant_system/logs/error.log",'a') as pending_error:
                                    pending_error.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Payment Status Pending Update Successful\n")
                                print("Payment Status Pending Update Successful")
                            elif update_payment_status_choice=="3":
                                update["payment_status"]="Cancelled"
                                with open("Restaurant_system/database/billing.json",'w') as cancelled:
                                    json.dump(data,cancelled,indent=4)
                                with open("Restaurant_system/logs/error.log",'a') as cancelled_error:
                                    cancelled_error.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Payment Status Cancelled Update Successful\n")
                                print("Payment Status Cancelled Update Successful")
                            else:
                                with open("Restaurant_system/logs/error.log",'a') as payment_invalid:
                                    payment_invalid.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Update Payment Status - Invalid Your Update Payment Status Choice\n")
                                print("Invalid Your Update Payment Status Choice")
                        elif update_choice=="3":
                            print("Program Back In Successful")
                            with open("Restaurant_system/logs/error.log",'a') as update_back:
                                update_back.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Progran Back in Successful.\n")
                            self.update_bill()
                        elif update_choice=="4":
                            with open("Restaurant_system/logs/error.log",'a') as file:
                                file.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Restaurant Management System - Update Bill - Close Successful\n")
                            print("Restaurant Management System - Update Bill - Close Successful.")
                            break
                        else:
                            with open("Restaurant_system/logs/error.log",'a') as file:
                                file.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - Update Bill - Invalid Your Update Bill Choice\n")
                            print("Invalid Your Update Bill Choice")
                        break
                if count==0:
                    with open("Restaurant_system/logs/error.log",'a') as update_error_bill:
                        update_error_bill.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - bill.json Bill Data is not found\n")
                    print("Data is not found")
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log",'a') as update_bill_error:
                update_bill_error.write(f"[{str(datetime.now())}] [ERROR] - Update Bill - bill.json File is not found\n")
            print("Data is not found")
            return
    def delete_bill(self):
        try:
            with open("Restaurant_sysytem/database/billing.json",'r') as delete_bill_file:
                delete_bill_data=json.load(delete_bill_file)
                print("\n=========================================================")
                print("                      Delete  Bill                       ")
                print("=========================================================")
                while True:
                    bill_id=input("Enter Bill ID: ")
                    if bill_id.isalnum():
                        break
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as delete_error:
                            delete_error.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - Bill ID - Alpha Number Value Only\n")
                        print("Alpha Number Value Only")
                for delete in delete_bill_data:
                    if delete["bill_id"]==bill_id:
                        print("\n=========================================================")
                        print("                  Confirm Delete Bill                    ")
                        print("=========================================================")
                        print("1. Confirm Delete Bill")
                        print("2. Cancel Delete Bill")
                        print("3. Back")
                        print("4. Exit")
                        confirm_choice=input("Enter Your Confirm Bill Choice: ")
                        if confirm_choice=="1":
                            delete_bill_data.remove(delete)
                            with open("Restaurant_system/database/billing.json",'w') as confirm:
                                json.dump(delete_bill_data,confirm,indent=4)
                            with open("Restaurant_system/logs/error.log",'a') as update_cash_error:
                                update_cash_error.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - Bill Delete Successful\n")
                            print("Bill Delete Successful")
                        elif confirm_choice=="2":
                            with open("Restaurant_system/logs/error.log",'a') as delete_cancel:
                                delete_cancel.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - Bill Cancel Successful\n")
                            print("Bill Cancel Successful")
                        elif confirm_choice=="3":
                            print("Program Back Successful")
                            with open("Restaurant_system/logs/error.log",'a') as delete_back:
                                delete_back.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - Program Back in Successful\n")
                            self.delete_bill()
                        elif confirm_choice=="4":
                            with open("Restaurant_system/logs/error.log",'a') as delete_exit:
                                delete_exit.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - Restaurant Management System Close Successful.\n")
                            print("Restaurant Management System Close Successful. ")
                            break
                        else:
                            with open("Restaurant_system/logs/error.log",'a') as confirm_error:
                                confirm_error.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - Confirm Bill - Invalid Your Confirm Bill Choice\n")
                            print("Invalid Your Confirm Bill Choice")
                else:
                    with open("Restaurant_system/logs/error.log",'a') as delete_bill_error:
                        delete_bill_error.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - bill.json: Bill Data is not found\n")
                    print("Bill Data is not found")
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log",'a') as delete_file:
                delete_file.write(f"[{str(datetime.now())}] [ERROR] - Delete Bill - bill.json: File is not found\n")
            print("Data is not found")
            return
    def menu(self):
        while True:
            print("=========================================================")
            print("                       Bill Menu                         ")
            print("=========================================================")
            print("1. Generate Bills ")
            print("2. View Bills")
            print("3. Search Bill")
            print("4. Update Bill")
            print("5. Delete Bill")
            print("6. Back")
            choice=input("Enter Your Choice: ")
            if choice=="1":
                self.generate_bill()
            elif choice=="2":
                self.view_bills()
            elif choice=="3":
                self.search_bill()
            elif choice=="4":
                self.update_bill()
            elif choice=="5":
                self.delete_bill()
            elif choice=="6":
                print("Program is back")
                break
            else:
                print("Invalid Your Choice")
                
                
# ob=Billing()
# ob.view_bills()
# ob.search_bill()
# ob.update_bill()
# ob.delete_bill()