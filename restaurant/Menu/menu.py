import os
import json
import datetime

path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\menu.json"
menu=os.path.join(path)
Path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
error=os.path.join(Path)


class Menu:
    def __init__(self):
        self.date=datetime.datetime.now()
        pass
    def read(self):
        with open(menu,"r") as file:
            data=json.load(file)
            return data
    def write(self,data):
        with open(menu,"w") as file:
            json.dump(data,file,indent=4)

    def add(self):
        try:
            data=self.read()
            
            count=len(data)
            menu={}
            
            print("============: FILL :============")
            count+=1
            item=input("ENTER FOOD ITEM : ")
            while True:
                h=input("ENTER HALF PRICE : ")
                if h.isdigit():
                    half=int(h)
                    break
                else:
                    print("YOU CAN ONLY WRITE NUMBERS")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [half price] {h}\n")
            while True:
                
                f=input("ENTER FULL PRICE : ")
                if f.isdigit():
                    full=int(f)
                    break
                else:
                    print("YOU CAN ONLY WRITE NUMBERS")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [full price] {f}\n")
            
            
            menu={
                "S.NO":count,
                "ITEM":item,
                "HALF":half,
                "FULL":full,
                
            }
            
            data.append(menu)
            self.write(data)  
            print("----------------------------------------------")
            print("\n=========: DATA SAVE SUCCESSFULLY :=========")
            print("----------------------------------------------")
        except Exception as e:
                            print("error",e)
    def update(self):
        try:
            data=self.read()
            def food():
                    print("\n========== UPDATE FOOD ==========")
                    food=input("ENTER CORRENT FOOD NAME : ")
                    Food=input("ENTER NEW FOOD NAME : ")
                    
                    for i in data:
                        if i["ITEM"]==food:
                            i["ITEM"]=Food
                            self.write(data)
                            print(f"{Food} IS SUCCESSFULLY UPDATE")
                            
                    else:
                        
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [ITEM] {food}\n")
            def half():
                    print("\n========== UPDATE HALF PRICE ===========")
                    
                    half=input("ENTER CORRENT HALF PRICE : ")
                    Half=input("ENTER NEW HALF PRICE : ")
                    
                    for i in data:
                        if i["HALF"]==half :
                            i["HALF"]=Half
                            self.write(data)
                            print(f"{Half} IS UPDATE SUCCESSFULLY")
                        
                    else:
                        
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [ITEM] {half}\n")
                            return False
            def full():
                    
                    full=input("ENTER CORRENT FULL PRICE : ")
                    Full=input("ENTER NEW FULL PRICE: ")
                    
                    for i in data:
                        if i["FULL"]==full :
                            i["FULL"]=Full
                            self.write(data)
                            print(f"{Full} IS UPDATE SUCCESSFULLY")
                    
                    else:
                        
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [ITEM] {half}\n")
                            
            while True:
                print("\n========= CHOOSE FROM MENU =========")
                print("1 : FOOD")
                print("2 : HALF PRICE")
                print("3 : FULL PRICE")
                print("4 : EXIT")
                print("======================================")

                choice=input("ENTER CHOICE : ")

                if choice=="1":
                    food()
                elif choice=="2":
                    half()
                elif choice=="3":
                    full()
                elif choice=="4":
                    print("==========: THANKS TO VISIT :==========")
                    break
                else:
                    print("CHOICE IS INVALID")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [full price] {choice}\n")

        except Exception as e:
                            print("error",e)

    def delete(self):
        try:
            data=self.read()
            while True:
                food=input("ENTER FOOD ITEM NAME : ")
                for i in data:
                    if i["ITEM"]==food:
                        data.remove(i)
                        self.write(data)
                        print("\n=============================")
                        print("===DATA SUCCESSFULLY DELETED===")
                        print("===============================")
                        break
                    else:
                        print("DATA NOT FOUND")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [ITEM] {food}\n")
        except Exception as e:
                            print("error",e)
    def view(self):
        try:
            data=self.read()
            
            print("=" *100)
            print("|                              WELCOME TO RESTAURANT                        |")
            print("=" *100)
            print(f"|{"S.NO":<10} {"ITEM":<60}{"HALF":<15}{"FULL":<15}|")
            print("-" *100)
            for i in data:
                print(f"|{i["S.NO"]:<10} {i["ITEM"]:<60}{i["HALF"]:<15}{i["FULL"]:<15}|")
                
        except Exception as e:
                            print("error",e)      
                
    def Menu(self):
        try:
            
            while True:
                    print("======== CHOOSE FROM MENU =========")
                    print("1 : ADD MENU")
                    print("2 : UPDATE MENU")
                    print("3 : DELETE FROM MENU")
                    print("4 : VIEW MANU")
                    print("5 : EXIT FROM MENU")
                    print("===================================")

                    choice=input("ENTER CHOICE : ")

                    if choice=="1":
                        self.add()
                    elif choice=="2":
                        self.update()
                    elif choice=="3":
                        self.delete()
                    elif choice=="4":
                        self.view()
                    elif choice=="5":
                        print("===: THANKS TO VISIT :===")
                        break
                    else:
                        print("COICE IS INVALID")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [ITEM] {choice}\n")
        except Exception as e:
                            print("error",e)
    #obj=Menu()
    #obj.Menu()