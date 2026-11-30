# from menu.menu import Menu
import os
import json
import datetime

path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\inventory.json"
Path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
inventory=os.path.join(path)
error=os.path.join(Path)

class Inventory:
    def __init__(self):
        self.date=datetime.datetime.now()
        pass
    def read(self):
        with open(inventory,"r") as file:
            data=json.load(file)
            return data
    def write(self,data):
        with open(inventory,"w") as file:
            json.dump(data,file,indent=4)
    def add(self):
        try:
            data=self.read()
            inventory={}
            
            item=input("ENTER INVENTORY ITEM : ")

            quantity=input("ENTER INVENTORY QUNTITY : ")
            stock=input("ENTER INVENTORY STATUS : ")
            while True:
                pric=input("ENTER PURCHASING PRICE : ")
                if pric.isdigit():
                    price=float(pric)
                    break
            

            inventory={
                "ITEM":item,
                "QUANTITY":quantity,
                "STOCK":stock,
                "PRICE":price,
            }    
            data.append(inventory)
            self.write(data)
            print("==============================================")
            print("            DATA SAVE SUCCESSFULLY            ")
            print("==============================================")
        except Exception as e:
                            print("error",e)
    def view(self):
        try:
            data=self.read()
            print("=" *60)
            print("|                        INVENTORY                             |")
            print("=" *60)
            print(f"|{"ITEM":<30}{"QUANTITY":<10}{"STOCK":<10}{"PRICE":<}|")
            print("-"*60 )
            for i in data:
                print(f"|{i["ITEM"]}{i["QUANTITY"]}{i["STOCK"]}{i["PRICE"]}|\n")
        except Exception as e:
                            print("error",e)
    def search(self):
        try:
            data=self.read()
            while True:
                item=input("ENTER SEARCH ITEM : ")
                for i in data:
                    if i["ITEM"]==item:
                        print(i)
                        self.write(data)
                    else:
                        print("INVALID ITEM")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [ITEM] {item}\n")
        except Exception as e:
                            print("error",e)
    def update(self):
        try:
            data=self.read()
            def item():
                while True:
                    item=input("ENTER CORRENT ITEM : ")
                    Item=input("ENTER NEW ITEM : ")
                    for i in data:
                        if i["ITEM"]==item:
                            i["ITEM"]=Item
                            self.write(data)
                            print("\n================================================")
                            print("            ITEM UPDATE SUCCESSFULLY            ")
                            print("================================================")
                        else:
                            print("INVALID ITEM")
                            with open(error,"a") as file:
                                file.write(f"[str{self.date}] [error] [ITEM] {item}\n")
                
            def quantity():
                quantity=input("ENTER CORRENT QUANTITY : ")
                Quantity=input("ENTER NEW QUANTITY : ")
                for i in data:
                    if i["QUANTITY"]==quantity:
                        i["QUANTITY"]=Quantity
                        self.write(data)
                        print("\n================================================")
                        print("          QUANTITY UPDATE SUCCESSFULLY          ")
                        print("================================================")
                    else:
                        print("INVALID ITEM")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [QUANTITY] {quantity}\n")
            def stock():
                stock=input("ENTER CORRENT STOCK : ")
                Stock=input("ENTER NEW STOCK : ")
                for i in data:
                    if i["STOCK"]==stock:
                        i["STOCK"]=Stock
                        self.write(data)
                        print("\n================================================")
                        print("            STOCK UPDATE SUCCESSFULLY           ")
                        print("================================================")
                    else:
                        print("INVALID ITEM")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [STOCK] {stock}\n")
            while True:
                print("\n=================================")
                print("             1 : ITEM            ")
                print("             2 : QUANTITY        ")
                print("             3 : STOCK           ")
                print("             4 : EXIT            ")
                print("=================================")  

                choice=input("ENTER CHOICE : ")
                if choice=="1":
                    item()
                elif choice=="2":
                    quantity()
                elif choice=="3":
                    stock()
                elif choice=="4":
                    print("THANKS TO VISIT")
                    break
                else:
                    print("INVALID")
                    print("INVALID ITEM")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [CHOICE] {choice}\n")
        except Exception as e:
                            print("error",e)
    def delete(self):
        try:
            data=self.read()  
            item=input("ENTER ITEM : ")
            for i in data:
                if i["ITEM"]==item:
                    data.remove(i)
                    self.write(data)
                    print("\n================================================")
                    print("            ITEM DELETED SUCCESSFULLY           ")
                    print("================================================")
                    return
                else:
                    print("INVALID")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [ITEM] {item}\n")
        except Exception as e:
                            print("error",e)
    def purchase(self):
        try:
            data=self.read()
            
            item=input("ENTER PURCHASING ITEM : ")
            quantity=input("ENTER PUCHASING QUANTITY : ")
            stock=input("ENTER PURCHASING STOCK : ")
            price=input("ENTER PUCHASING PRICE : ")

            for i in data:
                if i["ITEM"]==item:
                    i["QUANTITY"]=quantity 
                    i["STOCK"]=stock
                    i["PRICE"]=price
                    self.write(data)
                else:
                    print("INVALID ITEM")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [ITEM] {item}\n")
        except Exception as e:
                            print("error",e)
    def menu(self):
        try:
            while True:
                print("================ INVENTORY =================")
                print("1 : ADD IN INVENTORY")
                print("2 : SEARCH ITEM")
                print("3 : VIEW INVENTORY")
                print("4 : DELETE FROM INVENTORY")
                print("5 : EXIT ")

                choice=input("ENTER CHOICE : ")
                if choice=="1":
                    self.add()
                elif choice=="2":
                    self.search()
                elif choice=="3":
                    self.view()
                elif choice=="4":
                    self.update()
                elif choice=="5":
                    print("THANKS TO VISIT")
                    break
                else:
                    print("CHOICE IS INVALID")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [choice] {choice}\n")
        except Exception as e:
                            print("error",e)