import os
import json
import datetime

path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\bill.json"
Path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
PAth=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\order.json"

bill=os.path.join(path)
order=os.path.join(PAth)
error=os.path.join(Path)
total_price=0
class Bill:
    def __init__(self):
        self.date=datetime.datetime.now()
    def read(self):
        with open(bill,"r") as file:
            data=json.load(file)
            return data
        
    def write(self,data):
        with open(bill,"w") as file:
            json.dump(data,file,indent=4)
    def read_order(self):
        with open(order,"r") as file:
            Data=json.load(file)
            return Data
    def generate_bill(self):
        data=self.read()
        Data=self.read_order()
        Bill={}
        id=int(input("ENTER Order Id : "))
        # item=input("ENTER ITEM NAME : ")
        # while True:
        #     quantity=input("ENTER QUANTITY : ")
        #     if quantity=="HALF":
        #         qyt=0.5
        #         break
        #     if quantity=="FULL":
        #         qyt=1.5
        #         break
        #     else:
        #         print("INVALID QUANTITY")
        # p=input("ENTER PRICE : ")
        # if p.isdigit():
        #     price=int(p)
        # date=datetime.datetime.now()

        for i in Data:
            if i["ID"]==id  :
               subtotal = i["PRICE"]
               gst = subtotal * 8 / 100
               total_price = subtotal + gst
               break
        else:
            print("ORDER IS INCORRECT")
            with open(error,"a") as file:
                file.write(f"[str{self.date}] [error] {id}")
        for i in Data:
            Bill={
                "ITEM":i["ORDER"],
                "QUANTITY":i["QUANTITY"],
                "PRICE":total_price,
                "ID":id
            }
            data.append(Bill)
            self.write(data)
            print("BILL GENERATE SUCCESSFULLY")
        
        print("===========: BILL GENERATE SUCCESSFULLY :===========")
    def send(self):
        data=self.read()
        Data=self.read_order()
        print("="*60)
        print("                                BILL                                 ")
        print("="*60)
        print(f"{"ITEM":<30}{"QUANTITYT":<15}{"PRICE":<15}")
        for i in Data:
            print(f"{i["ORDER"]:<30}{i["QUANTITY"]:<15}{i["PRICE"]:<15}")
            print(f"{"gst":<44} {"8%"}")
            print("-"*60)
            for i in data:
                print(f"{"GRAND TOTAL":<45}{i["PRICE"]:<15}")
            print("="*60)
            

