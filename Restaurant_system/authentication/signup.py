from Restaurant_system.authentication.staff_view import View
from Restaurant_system.authentication.staff_update import Update
from Restaurant_system.authentication.staff_delete import Delete
from Restaurant_system.food_management.food_menu import Add_food
from Restaurant_system.food_management.food_menu import Update
from Restaurant_system.food_management.food_menu import View_food
from Restaurant_system.food_management.food_menu import delete
from Restaurant_system.inventory.inventory import Inventory
from Restaurant_system.table_booking.table import Table_Menu
from Restaurant_system.order_management.order import Order_Menu
from Restaurant_system.billing.generate_bill import Billing
from Restaurant_system.table_booking.table import Table

import json
import uuid
import datetime
import stdiomask





class Admin_signup:
    
    def admin_signup(self):
        with open("Restaurant_system/database/admin.json","r") as file:
            data=json.load(file)
            
        try:
            while True:
                uid=str(uuid.uuid4())[:4]
                name = input("Please Enter The Name:")
                if len(name)>2:
                    if name.isalpha():
                        break
                        
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.datetime.now())}] [ERROR] - Name - invalid your name \n")
                        print("Invalid Your Name")
                else:
                    with open("Restaurant_system/logs/errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Name -  Minimum 2 Character \n")
                    print("Invalid Name")
            
           
            while True:
                email=input("Please Enter Email ID: ")
                if len(email)>6:
                    if "@" in email and ".com" in email:
                        break
                    else:
                        print("Invalid Your Email ID")
                else:
                    with open("Restaurant_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - email - Invalid Your    Email \n")
                    print("Invalid email")
         
            while True:
                password=stdiomask.getpass("Please Enter Password: ",mask="*")
                if len(password)>5:
                    if password.isalnum():
                        break
                    else:
                        print("Invalid Your Password")
                else:
                    print("Please 6 character password try again")
                    
                    with open("Restaurant_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - password - Invalid Your Password \n")
                    print("Invalid password")
        except Exception as e:
            print("error",e)    

        date_time=datetime.datetime.now()
        dictionary={
            "uid":uid,
            "name":name,
            "email":email,
            "password":password,
            "date_time":str(date_time),
            "role":"admin"
        }
        data.append(dictionary)
        with open("Restaurant_system/database/admin.json","w") as file:
            json.dump(data,file,indent=4)
        print("data save succesfully")
class Admin_signin():
    def admin_signin(self):
        try:
            with open("Restaurant_system/database/admin.json", 'r') as file:
                data = json.load(file)
                while True:
                    email = input("Please Enter Email ID: ").strip()

                    if len(email) > 6:
                        if "@" in email and ".com" in email:
                            break
                        else:
                            with open("Restaurant_system/logs/error.log", 'a') as file:
                                file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Email - Invalid Your Email\n")
                            print("Invalid Your Email ID")
                    else:
                        with open("Restaurant_system/logs/error.log", 'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Email - Invalid Your Email\n")
                        print("Invalid Email")

                while True:
                    password = stdiomask.getpass("Please Enter Password: ", mask="*")

                    if len(password) > 5:
                        if password.isalnum():
                            break
                        else:
                            with open("Restaurant_system/logs/error.log", 'a') as file:
                                file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Password - Invalid Password\n")
                            print("Invalid Your Password")
                    else:
                        with open("Restaurant_system/logs/error.log", 'a') as file:
                            file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Password - Minimum 6 Characters Required\n")
                        print("Please 6 Character Password Try Again")

                for i in data:
                    if i["email"] == email and i["password"] == password:
                        print("signin Successful")
                        return True

                else:
                    with open("Restaurant_system/logs/error.log", 'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Admin Login - Invalid Email And Password\n")

                    print("Invalid Email and Password")
                    print("Please Try Again\n")

        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log", 'a') as file:
                file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Admin JSON File Not Found\n")
            print("Admin Data Not Found")
            return False
        except json.JSONDecodeError:
            with open("Restaurant_system/logs/error.log", 'a') as file:
                file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Admin JSON Format\n")
            print("Admin JSON File Is Invalid")
            return False


class staff_signup :
    
    def staff_signup(self):
        with open("Restaurant_system/database/staff.json","r") as file:
            data=json.load(file)
        try:
            while True:
                uid=str(uuid.uuid4())[:4]
                name = input("Please Enter The Name:")
                if len(name)>2:
                    if name.isalpha():
                        break
                        
                    else:
                        with open("Restaurant_system/logs/error.log",'a') as file_name:
                            file_name.write(f"[{str(datetime.datetime.now())}] [ERROR] - Name - invalid your name \n")
                        print("Invalid Your Name")
                else:
                    with open("Restaurant_system/logs/errors.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Name -  Minimum 2 Character \n")
                    print("Invalid Name")
            
        except Exception as e:
            print("error e",e)   
                
        try:            
            while True:
                email=input("Please Enter Email ID: ")
                if len(email)>6:
                    if "@" in email and ".com" in email:
                        break
                    else:
                        print("Invalid Your Email ID")
                else:
                    with open("Restaurant_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - email - Invalid Your    Email \n")
                    print("Invalid email")
        except Exception as e:
            print("error ",e)     
            
        try:        
            while True:
                password=stdiomask.getpass("Please Enter Password: ",mask="*")
                if len(password)>5:
                    if password.isalnum():
                        break
                    else:
                        print("Invalid Your Password")
                else:
                    print("Please 6 character password try again")
                    
                    with open("Restaurant_system/logs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - password - Invalid Your Password \n")
                    print("Invalid password")
        except Exception as e:
            print("error",e)    

        date_time=datetime.datetime.now()
        dictionary={
            "uid":uid,
            "name":name,
            "email":email,
            "password":password,
            "date_time":str(date_time),
            "role":"staff"
        }
        data.append(dictionary)
        with open("Restaurant_system/database/staff.json","w") as file:   
            json.dump(data,file,indent=4)
        print("data save succesfully")


class staff_signin:
    def signin(self):

        with open("Restaurant_system/database/staff.json", 'r') as file:
            data = json.load(file)
        while True:
            email = input("Please Enter Email ID: ")
            if len(email) > 6 and "@" in email and ".com" in email:
                email_exists = False

                for i in data:
                    if i["email"] == email:
                        email_exists = True
                        break
                if email_exists:
                    print("Email already registered. Please enter another email.")
                    continue
                else:
                    break
            else:
                print("Invalid Email ID")

                with open("Restaurant_system/logs/error.log", 'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Email\n")
        while True:
            password = stdiomask.getpass("Please Enter Password: ", mask="*")
            if len(password) > 5 and password.isalnum():
                break
            else:
                print("Invalid Password. Please try again.")

                with open("Restaurant_system/logs/error.log", 'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Password\n")
        while True:
            for i in data:
                if i["email"] == email and i["password"] == password:
                    print("Staff Signin Successful")
                    return

            print("Invalid Email and Password. Please try again.")
            email = input("Please Enter Email ID: ")
            password = stdiomask.getpass( "Please Enter Password: ", mask="*")    
def tab_menu():
    while True:
        print("================================")
        print("*       table management       *")
        print("=================================")
        print("1. Table Booking")
        print("2. cancell table booking")
        print("3. view table booking")
        print("4. Back")

        choice=input("please enter the choice")
        if choice=="1":
            obj=Table()
            obj.table_booking()
        elif choice=="2":
            obj=Table()
            obj.cancel_table_booking()
        elif choice=="3":
            obj=Table()
            obj.view_table()
        elif choice=="4":
            obj=Menu_Management()
            obj.menu_management()
            print("Back")
            break
        else:
            print("exit")    
           
            
            
            
            
class Food_management:
    def food_management(self):
        while True:
            print("========================================")
            print("            FOOD MANAGEMENT              ")
            print("=========================================") 
            print("1.add_food")
            print("2.update_food")
            print("3.view_food")
            print("4.delete_food")
            print("5.back")
            choice=input("please enter the choice ")
            
            if choice=="1":
                obj=Add_food()
                obj.add_food()
            elif choice=="2":
                obj=Update ()
                obj.update()
            elif choice=="3":
                obj=View_food() 
                obj.view_food() 
            elif choice=="4":
                obj=delete()
                obj.delete()
            elif choice=="5":
                obj=Menu_Management()
                obj.menu_management()
            else:
                print("invalid food_management")       
            
            
        
class Staff_Management:
    def staff_management(self):
        while True:
            print("========================================")
            print("             Staff Management           ")
            print("========================================")
            print("1. Sign Up")
            print("2. Sing In")
            print("3. View Staff")
            print("4. Update Staff") 
            print("5. Delete Staff") 
            print("6. Back")            
            choice=input("Enter Your Choice: ")
            if  choice=="1":
                obj=staff_signup()
                obj.staff_signup()
            elif choice=="2":
                obj=staff_signin()
                obj.signin()
            elif choice=="3":
                obj=View()
                obj.view()
            elif choice=="4":
                obj=Update()
                obj.update()
            elif choice=="5":
                obj=Delete()
                obj.delete()
            elif choice=="6":
                obj=Menu_Management()
                obj.menu_management()
                
            else:
                print("Invalid Your Staff Choice")

class staff_menu_management:
    def staff_menu(self):
        while True:
            
        
            print("========================================")
            print("         staff Menu Management          ")
            print("========================================")
            print("1. Order Managemnet")
            print("2. Table Management")
            print("3. Food management")
            print("4. billing management")
            print("5. exit ")
            
            choice=input("Enter Your Choice: ")
    
            if choice=="1":
                obJ=Order_Menu()
                obJ.order_menu()
                
            elif choice=="2":
                obj=Table_Menu()
                obj.table_menu()
                
            elif choice=="3":
                obj=Food_management()
                obj.food_management()
            elif choice=="4":
                obj=Billing()
                obj.menu()
            elif choice=="5":
                print("Exit ") 
                break     
            else:
                print("Invalid Your Choice")
            

class Menu_Management:
    def menu_management(self):
        print("========================================")
        print("         Admin Menu Management          ")
        print("========================================")
        print("1. Staff Management")
        print("2. Food Management")
        print("3. Inventory Management")
        print("4. Table Management")
        print("5. Order Managemnet")
        print("6. billing management")
        print("7. back ")
        
        
        choice=input("Enter Your Choice: ")
        if choice=="1":
            obj=Staff_Management()
            obj.staff_management()
        elif choice=="2":
            obj=Food_management()
            obj.food_management()
        elif choice=="3":
            obj=Inventory()
            obj.inventory_menu()
        elif choice=="4":
            obj=Table_Menu()
            obj.table_menu()
        elif choice=="5":
            obJ=Order_Menu()
            obJ.order_menu()
        elif choice=="6":
            obj=Billing()
            obj.menu()
        elif choice=="7":
            print("back to admin menu")      
        else:
            print("Invalid Your Choice")
        
        