import json
import os
import uuid
import datetime

path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\booking.json"
Path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
booking=os.path.join(path)
error=os.path.join(Path)

class Booking:
    def __init__(self):
        self.id=int(uuid.uuid4().hex[:4],16)
        self.date=datetime.datetime.now()
        pass
    def read(self):
        with open(booking,"r") as file:
            data=json.load(file)
            return data
    def write(self,data):
        with open(booking,"w") as file:
            json.dump(data,file,indent=4)
    def booking(self):
        try:
            data=self.read()
            count=len(data)
            customer={}
            while True:
                name=input("ENTER CUSTOMER'S NAME : ")
                if len(name)>2 and name.isalpha():
                    break
                else:
                    print("INVALID NAME")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {name}\n")
            while True:
                number=input("ENTER CUSTOMER'S PHONE NUMBER : ")
                if len(number)==10 and number.isdigit():
                    mobile_number=int(number)
                    break
                else:
                    print("INVALID NUMBER")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {number}\n")
            while True:
                num=input("ENTER GUESTS NUMBER : ")
                if num.isdigit():
                    number=int(num)
                    break
                else:
                    print("YOU CAN ONLY ENTER NUMBERS")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {num}\n")
            while True:
                table_num=input("ENTER GUESTS NUMBER : ")
                if table_num.isdigit():
                    table_number=int(num)
                    break

                else:
                    print("YOU CAN ONLY ENTER NUMBERS")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {table_num}\n")
            date=input("ENTER BOOKING DATE : ")
            time=input("ENTER BOOKING TIME : ")
            id=int(uuid.uuid4().hex[:4],16)
            count+=1
            if count==15:
                print("ALL TABLES ARE BOOK ")
            

            customer={
                "S.NO":count,
                "NAME":name,
                "PHONE_NUMBER":mobile_number,
                "GUESTS_NUMBER":number,
                "TABLE_NUMBER":table_number,
                "DATE":date,
                "TIME":time,
                "ID":id
            }
            data.append(customer)
            self.write(data)
            print("============: TABLE BOOKED SUCCESSFULLY :============")

            print(f"YOUR ID IS {self.id} DON'T FORGET IT")
        except Exception as e:
                            print("error",e)
    def search(self):
        try:
            data=self.read()
            name=input("ENTER CUSTOMER'S NAME : ")
            id=input("ENTER BOOKING ID : ")
            for i in data:
                if i["NAME"]==name and  i["ID"]==id:
                    print(i)
                    return
                else:
                    print("INVALID DETAILS")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {name} {id}\n")
        except Exception as e:
                            print("error",e)
    def update(self):
        try:
            data=self.read()
            def name():
                while True:
                    name=input("ENTER CORRENT NAME : ")
                    Name=input("ENTER NEW NAME : ")
                    for i in data:
                        if i["NAME"]==name:
                            i["NAME"]=Name
                            self.write(data)
                            break
                        else:
                            print("DATA NOT FOUND")
                            with open(error,"a")as file:
                                file.write(f"[str{self.date}] [error] {name}\n")
            def phone_number():
                while True:
                    num=input("ENTER CORRENT PHONE NUMBER : ")
                    Num=input("ENTER NEW PHONE NUMBER : ")

                    for i in data:
                        if i["PHONE_NUMBER"]==num:
                            i["PHONE_NUMBER"]=Num
                            self.write(data)
                            break
                        else:
                            print("DATA NOT FOUND")
                            with open(error,"a")as file:
                                file.write(f"[str{self.date}] [error] {num}\n")

            def table_number():        
                while True:
                    num=input("ENTER CORRENT TABLE NUMBER : ")
                    Num=input("ENTER NEW TABLE NUMBER : ")

                    for i in data:
                        if i["TABLE_NUMBER"]==num:
                            i["TABLE_NUMBER"]=Num
                            if i["TABLE_NUMBER"] in data:
                                print("TABLE IS ALREADY BOOK BY SOMEONE")
                            self.write(data)
                            break
                        else:
                            print("DATA NOT FOUND")
                            with open(error,"a")as file:
                                file.write(f"[str{self.date}] [error] {num}\n")


            def guest_number():        
                while True:
                    num=input("ENTER CORRENT GUEST NUMBER : ")
                    Num=input("ENTER NEW GUEST NUMBER : ")

                    for i in data:
                        if i["GUESTS_NUMBER"]==num:
                            i["GUESTS_NUMBER"]=Num
                            self.write(data)
                            break
                        else:
                            print("DATA NOT FOUND")
                            with open(error,"a")as file:
                                file.write(f"[str{self.date}] [error] {num}\n")
            while True:
                print("========== UPDATE ===========")
                print("1 : NAME")
                print("2 : PHONE NUMBER")
                print("3 : TABLE NUMBER")
                print("4 : GUEST NUMBER")
                print("5 : EXIT")

                choice=input("ENTER CHOICE : ")
                if choice=="1":
                    name()
                elif choice=="2":
                    phone_number()
                elif choice=="3":
                    table_number()
                elif choice=="4":
                    guest_number()
                elif choice=="5":
                    print("THANKS TO VISIT")
                    break
                else:
                    print("INVALID")
        except Exception as e:
                            print("error",e)
    def cancel(self):
        try:
            data=self.read()
            while True:
                id=int("ENTER BOOKING ID :")
                for i in data:
                    if i["ID"]==id:
                        data.remove(i)
                        self.write(data)
                        break
                else:
                    print("INVALID")
        except Exception as e:
                            print("error",e)
    def book(self):
        try:
                while True:
                    print("\n====================")
                    print("|    1 : BOOKING   |")
                    print("|    2 : UPDATE    |")
                    print("|    3 : SEARCH    |")
                    print("|    4 : CANCEL    |")
                    print("|    5 : EXIT      |")
                    print("====================")

                    choice=input("ENTER CHOICE : ")

                    if choice=="1":
                        self.booking()
                    elif choice=="2":
                        self.update()
                    elif choice=="3":
                        self.search()
                    elif choice=="4":
                        self.cancel()
                    elif choice=="5":
                        print("THANKS TO VISIT")
                        break
                    else:
                        print("INVALID")
        except Exception as e:
                            print("error",e)