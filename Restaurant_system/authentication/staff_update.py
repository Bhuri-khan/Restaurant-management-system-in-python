import json
import datetime
class Update:
    def update(self):

        try:
            with open("Restautrant_system/database/staff.json",'r') as file:
                update_data=json.load(file)
            while True:
                email=input("Enter Email ID & ID : ")
                if email:
                    break
                else:
                    with open("Restaurant_system/logs/error.log",'a') as invalid_email_error:
                        invalid_email_error.write(f"[{str(datetime.datetime.now())}] [ERROR]  - Email ID or ID - Invalid Email ID & ID\n")
                    print("Invalid Email ID & ID")
            found=0
            for update in update_data:
                if update["email"]==email or update["id"]==email:
                    found=1
                    while True:
                        print("================================")
                        print("--------- Update Menu ----------")
                        print("================================")
                        print("1. Name Update")
                        print("2. Email Update")
                        print("3. Phone Number Update")
                        print("4. Exit")
                        update_choice=input("Enter Update Choice: ")
                        if update_choice=="1":
                            while True:
                                new_name=input("Enter New Name: ").strip()
                                if len(new_name)>2:
                                    if new_name.replace(" ","").isalpha():
                                        break
                                    else:
                                        with open("Restaurant_system/logs/error.log",'a') as update_name_error:
                                            update_name_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Name - Alpha Value Only\n")
                                        print("Alpha Value Only")
                                else:
                                    with open("Restaurant_system/logs/error.log",'a') as new_name_allow:
                                        new_name_allow.write(f"[{str(datetime.datetime.now())}][ERROR] - Update  - New Name - Maximum 3 Character Allow\n")
                                    print("Maximum 3 Character Allow")
                            update["name"]=new_name
                            with open("Restaurant_system/database/staff.json",'w') as name:
                                json.dump(update_data,name,indent=4)
                            with open("Restaurant_management_system/logs/error.log",'a') as name_log:
                                name_log.write(f"[{str(datetime.datetime.now())}] [ERROR]- Name Update Successful {email}\n")
                            print("Name Update Successful")
                        elif update_choice=="2":
                            while True:
                                try:
                                    new_email=input("Enter New Email: ")
                                    if len(new_email)>5:
                                        if new_email.isalnum():
                                            break
                                        else:
                                            with open("Restaurant_system/logs/error.log",'a') as new_password_alpha:
                                                new_password_alpha.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Alpha Number Value Only\n")
                                            print("Alpha Number Value Only")
                                    else:
                                        with open("Restaurant_system/logs/error.log",'a') as password_greater:
                                            password_greater.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Password must be at leasts 6 Digit\n")
                                        print("Password must be at leasts 6 Digits")
                                except ValueError:
                                    with open("Restaurant_system/logs/error.log",'a') as new_password_error:
                                        new_password_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - New Password - Alpha Number Value Only\n")
                                    print("Alpha Number Value Only")
                            update["email"]=new_email
                            with open("Restaurant_sysytem/database/staff.json",'w') as password:
                                json.dump(update_data,password,indent=4)
                            with open("Restaurant_system/logs/error.log",'a') as password_log:
                                password_log.write(f"[{str(datetime.datetime.now())}] [INFO]- Password Update Successful {email}\n")
                            print("Email Update Successful")
                        elif update_choice=="3":
                            while True:
                                try:
                                    new_phone_number=input("Enter New Phone Number: ")
                                    if len(new_phone_number)>9:
                                        if new_phone_number.isalnum():
                                            break
                                        else:
                                            with open("Restaurant_system/logs/error.log",'a') as new_password_alpha:
                                                new_password_alpha.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Alpha Number Value Only\n")
                                            print("Alpha Number Value Only")
                                    else:
                                        with open("Restaurant_system/logs/error.log",'a') as password_greater:
                                            password_greater.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Password must be at leasts 6 Digit\n")
                                        print("Password must be at leasts 6 Digits")
                                except ValueError:
                                    with open("Restaurant_system/logs/error.log",'a') as new_password_error:
                                        new_password_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - New Password - Alpha Number Value Only\n")
                                    print("Alpha Number Value Only")
                            update["phone_number"]=new_phone_number
                            with open("Restaurant_sysytem/database/staff.json",'w') as phone:
                                json.dump(update_data,phone,indent=4)
                            with open("Restaurant_system/logs/error.log",'a') as password_log:
                                password_log.write(f"[{str(datetime.datetime.now())}] [ERROR]- Password Update Successful {email}\n")
                            print("Phone Number Update Successful")
                        elif update_choice=="4":
                            with open("Restaurant_system/logs/error.log",'a') as exit:
                                exit.write(f"[{str(datetime.datetime.now())}] [ERROR]] - EXIT Program Close Successfully {email}\n")
                            print("Restaurant Management System Close Successfully.")
                            break
                        else:
                            with open("Restaurant_system/logs/error.log",'a') as update_staff_choice:
                                update_staff_choice.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update Staff - Update - Invalid Your Update Choice\n")
                            print("Invalid Your Update Choice")
            if found==0:
                with open("Restaurant_system/logs/error.log",'a') as invalid_email:
                    invalid_email.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Email ID {email}\n")
                print("Invalid Email ID")
                return
            else:
                with open("Restaurant_system/logs/error.log",'a') as data_not_found:
                    data_not_found.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - Data is no found\n")
                print("Data is Not found")
                return
        except FileNotFoundError:
            with open("Restaurant_system/logs/error.log",'a') as update_staff:
                update_staff.write(f"[{str(datetime.datetime.now())}] [ERROR] Update  - staff.json: File  id not found\n")
            print("Data Not Found")
            return
        
        