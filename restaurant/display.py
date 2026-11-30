from .authentication.admin import Admin_login
from .authentication.admin import Admin
from .authentication.staff import Staff_login
from .Menu.menu import Menu
from .order.order import Order
from .booking.booking import Booking
from .inventory.inventory import Inventory
from .billing.bills import Bill
from .authentication.staff import Staff


def admin():
    try:
        while True:
            print("==============: ADMIN :==============")
            print("1 : MENU")
            print("2 : INVENTORY")
            print("3 : VIEW BOOKING DETAILS")
            print("4 : VIEW STAFF DETAILS")
            print("5 : VIEW ORDERS")
            print("6 : ADMIN DASHBOURD")
            print("7 : STAFF MANAGMENT")
            print("======================================")

            choice=input("CHOOSE FROM MENU AND ENTER HERE A NUMBER : ")

            if choice=="1":
                obj=Menu()
                obj.Menu()
            elif choice=="2":
                obj=Inventory()
                obj.menu()
            elif choice=="3":
                obj=Booking()
                obj.booking()
            elif choice=="4":
                obj=Staff()
                obj.view()
            elif choice=="5":
                obj=Order()
                obj.view()
            elif choice=="6":
                obj=Admin_login()
                obj.menu()
            elif choice=="7":
                obj=Staff()
                obj.s
            elif choice=="7":
                print("THANKS TO VISIT")
                break
            else:
                print("CHOICE IS INVALID")
    except Exception as e:
                        print("error",e)
def menu():
    try:
        while True:
            print("================================")
            print("1 : SEE MENU")
            print("2 : ORDER")
            print("3 : TABLE BOOKING")
            print("4 : BILL")
            print("5 : EXIT")

            choice=input("ENTER CHOICE : ")
            if choice=="1":
                obj=Menu()
                obj.view()
            elif choice=="2":
                obj=Order()
                obj.main()
            elif choice=="3":
                obj=Booking()
                obj.book()
            elif choice=="4":
                obj=Bill()
                obj.send()
            elif choice=="5":
                print("THANKS TO VISIT")
                break
            else:
                print("INVALID")
    except Exception as e:
                        print("error",e)

def staff():
    try:
        while True:
            print("\n=============: STAFF :=============")
            print("1 :REGISTRATION")
            print("2 :LOGIN")
            print("3 :GENERATE BILL")
            print("4 :EXIT")
            print("\n===================================")

            choice=input("SELECT FROM MENU AND ENTER HERE A NUMBER : ")
            if choice=="1":
                obj=Staff()
                obj.signup()
            elif choice=="2":
                obj=Staff_login()
                obj.staff_login()
                menu()
                
            elif choice=="3":
                obj=Bill()
                obj.generate_bill()
            elif choice=="4":
                print("THANKS TO VISIT")
                break
            else:
                print("CHOICE IS INVALID TRY AGAIN....")
    except Exception as e:
                        print("error",e)
def main():
    try:
        
        while True:
            print("\n=============: WELCOME :==============")
            print("1 : ADMIN")
            print("2 : STAFF")
            print("3 : EXIT")
            print("\n======================================")

            choice=input("SELECT A NUMBER FROM LIST AND ENTER HERE : ")

            if choice=="1":
                admin()
            elif choice=="2":
                staff()
            elif choice=="3":
                print("THANKS TO VISIT")
                break
            else:
                print("INVALID CHOICE TRY AGAIN......")
    except Exception as e:
                        print("error",e)