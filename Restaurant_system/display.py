from Restaurant_system.authentication.signup import Admin_signin
from Restaurant_system.authentication.signup import staff_signup
from Restaurant_system.authentication.signin import staff_signin
from Restaurant_system.authentication.signup import Menu_Management
# from Restaurant_system.authentication.signup import Food_management
# from Restaurant_system.table_booking.table import Table_menu
from Restaurant_system.authentication.signup import staff_menu_management
class Main_menu:
    def menu(self):
        while True:
            print("--------------ADMIN_MENU-----------------")
            print("1.Admin_signin")
            print("2.staff_signup")
            print("3.staff_signin")
            print("4.exit")
            choice = input("please enter the choice:  ")
            if choice=="1":
                ob=Admin_signin()
                ob.admin_signin()
                obj=Menu_Management()
                obj.menu_management()
            elif choice=="2":
                ob=staff_signup()
                ob.staff_signup()
            elif choice=="3":
                ob=staff_signin()
                ob.signin()
                ob=staff_menu_management()
                ob.staff_menu()
            elif choice=="4":
                print("exit")
                
            else:
                print("sorry please try again")
# ob=Main_menu()
# ob.menu()