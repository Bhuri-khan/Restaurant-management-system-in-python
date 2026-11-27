# from Restaurant_system.authentication.signup import Admin_signup,staff_signup
from Restaurant_system.authentication.signup import Admin_signup,staff_signup

import json
import datetime

class Admin_signin:
    def admin_signin(self):         
        with open("Restaurant_system/database/admin.json",'r') as file:
            data=json.load(file)  
        with open("Restaurant_system/database/staff.json",'r') as file:
            data=json.load(file)
        data=data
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
            password=input("Please Enter Password: ")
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
                       
        for i in data:
            if i["email"]==email and i["password"]==password:
                print("Login Successful")
                break
        else:
            print("Invalid Email and Password")
                

        
                     
class staff_signin:
    def signin(self):         
        with open("Restaurant_system/database/staff.json",'r') as file:
            data=json.load(file)  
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
            password=input("Please Enter Password: ")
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
                       
        for i in data:
            if i["email"]==email and i["password"]==password:
                print("Login Successful")
            break
        else:
            print("Invalid Email and Password")
                                   
      
            
