import os
import json
import datetime
import uuid

path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\menu.json"
order=os.path.join(path)
Path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
error=os.path.join(Path)
PAth=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\order.json"
write=os.path.join(PAth)

class Order:
    def __init__(self):
        self.date=datetime.datetime.now()
        pass
    def read(self):
        with open(write,"r") as file:
            data=json.load(file)
            return data
    def write(self,data):
        with open(write,"w") as file:
            json.dump(data,file,indent=4)
    def menu(self):
        with open(order,"r") as file:
            Data=json.load(file)
            return Data

    def order(self):
        try:
            data=self.read()
            count=len(data)
        
            item=input("ENTER ITME(FOOD) : ")
            quantity=input("ENTER HALF/FULL : ")
            while True:
                pric=input("ENTER PRICE : ")
                if pric.isdigit():
                    price=int(pric)
                    break
                else:
                    print("INVALID PRICE")
            
            Data=self.menu()
            for i in Data:
                if i["ITEM"]==item:
                    print("=============: ORDER PLACED SUCCESSFULLY :=============")
                    self.write(data)
                    break
                    
            else:
                print("THIS ITEM IS NOT AVAILABLE")
            id=int(uuid.uuid4().hex[:4],16)
            count+=1
            order={
                "S.NO":count,
                "ORDER":item,
                "QUANTITY":quantity,
                "PRICE":price,
                "ID":id
            }
            data.append(order)
            self.write(data)
            print(id)
        except Exception as e:
                            print("error",e)
        
    def update(self):
        try:
            data=self.read()
            def food():
                id=int(input("ENTER ORDER ID : "))
                food=input("ENTER CORRENT ITEM : ")
                Food=input("ENTER NEW ITEM : ")
                for i in data:
                    if i["ORDER"]==food :
                        if i["ID"]==id:
                            i["ORDER"]=Food
                            self.write(data)
                            print(f"{i["ORDER"]} IS SUCCESSFULLY UPDATE ")
                            return True
                            
                else:
                    print("THIS IS NOT IN ORDER LIST")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [ITEM] {food}\n")

            
            def quantity():
                id=int(input("ENTER ORDER ID : "))
                quantity=input("ENTER CORRENT QUANTITY : ")
                Quantity=input("ENTER NEW QUANTITY : ")
                if quantity != ["half","full"]:
                    print("INVALID QUANTITY")
                for i in data:
                    if i["QUANTITY"]==quantity and i["ID"]==id:
                        
                        i["QUANTITY"]=Quantity
                        self.write(data)
                        print(f"{i["QUANTITY"]} IS SUCCESSFULLY UPDATE")
                        return True
                else:
                    print("QUANTITY IS INVALID")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [ITEM] {quantity}\n")
            
            while True:
                print("===========: CHOOSE FROM MENU :============")
                print("1 : ITEM")
                print("2 : QUANTITY")
                print("3 : EXIT")

                choice=input("ENTER CHOICE : ")
                if choice=="1":
                    food()
                elif choice=="2":
                    quantity()
            
                elif choice=="3":
                    print("=======: THANKS TO VISIT :=======")
                    break
                else:
                    print("invalid choice")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {choice}\n")
        except Exception as e:
                            print("error",e)

    def delete(self):
        try:
            data=self.read()
            print(data)
            id=int(input("ENTER ORDER ID : "))
            for i in data:
                if i["ID"]==id:
                    data.remove(i)
                    self.write(data)
                    print(f"{i["ORDER"]} IS SUCCESSFULLY DELETED")
                    return
        except Exception as e:
                            print("error",e)
    def view(self):
        try:
            data=self.read()
            print("=================: ORDERS :=================")
            print(data)
        except Exception as e:
                            print("error",e)
        
    def main(self):
        try:
            while True:
                print("\n=========== CHOOSE FROM MENU ============")
                print("1 : ORDER")
                print("2 : UPDATE ORDER")
                print("3 : DELETE ORDER")
                print("4 : EXIT FROM ORDER")
                choice=input("ENTER CHOICE : ")

                if choice=="1":
                    self.order()
                elif choice=="2":
                    self.update()
                elif choice=="3":
                    self.delete()
                elif choice=="4":
                    print("=====: THANKS TO VISIT :=====")
                    break
                else:
                    print("CHOICE IS INVALID") 
        except Exception as e:
            print("error",e)

        