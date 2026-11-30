import os
import json
import uuid
import datetime

path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\users.json"
Path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
staff=os.path.join(path)
error=os.path.join(Path)

class Staff:
    def __init__(self):
        self.date=datetime.datetime.now()
        self.staff_id=int(uuid.uuid4().hex[:4],16)
    def read(self):
        with open(staff,"r") as file:
            data=json.load(file)
            return data
    def write(self,data):
        with open(staff,"w") as file:
            json.dump(data,file,indent=4)  
    def signup(self):
        try:
            data=self.read()
            staff_data={}
            print("========: staff registration :========")
            while True:
                name=input("enter staff's name : ")
                if len(name)>2:
                    break
                else:
                    print("invalid name")  
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [name] {name}\n")  
            while True:
                email=input("enter staff's email : ")
                if "@" in email and email.endswith("gmail.com"):
                    for i in data:
                        if i["EMAIL"]==email:
                            print("email is already registered")
                    break
                else:
                    print("invalid email")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [name] {email}\n") 
                
            while True:
                password=input("enter staff's password : ")
                if len(password)>=6 and password.isalnum():
                    break
                else:
                    print("invalid password")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [name] {password}\n")
            while True:
                number=input("enter staff's phone number : ")
                if len(number)==10:
                    
                    break
                else:
                    print("invalid number")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [name] {number}\n")
            staff_id=self.staff_id
            role="staff"
            staff_data={
                "NAME":name,
                "EMAIL":email,
                "PASSWORD":password,
                "NUMBER":number,
                "ID":staff_id,
                "ROLE":role
            }
            data.append(staff_data)
            self.write(data)
            print("============================")
            print("save staff data successfully")
            print("============================")
        except Exception as e:
                    print("error",e)
    def update(self):
        try:
            data=self.read()
            while True:
                print("=======: for update choose from menu :=======")
                print("1 : name")
                print("2 : email")
                print("3 : password")
                print("4 : number")
                print("5 : exit")

                while True:
                    choice=input("enter choice : ")
                    if choice.isdigit():
                       ch=int(choice)
                       break
                if ch==1:
                    name=input("enter corrent name : ")
                    name1=input("enter new name : ")
                    found=False
                    for i in  data:
                        if i["NAME"]==name:
                            i["NAME"]=name1
                            print(f"update name - {i["NAME"]}")
                            
                            found=True
                            return
                        if found:
                            self.write(data)
                            print("update successfully")
                                    
                        else:
                            print("invalid name")
                            with open(error,"a") as file:
                                file.write(f"[str{self.date}] [error] [update name] = {name} [new name] {name1}")
                elif ch==2:
                    email=input("enter corrent email : ")
                    email1=input("enter new email : ")
                    found=False
                    for i in  data:
                        if i["EMAIL"]==email:
                            i["EMAIL"]=email1
                            print(f"update email - {i["EMAIL"]}")
                            
                            found=True
                            return
                        if found:
                            self.write(data)
                            print("update successfully")
                                
                        else:
                            print("invalid email")     
                            with open(error,"a") as file:
                                file.write(f"[str{self.date}] [error] [update email] = {email} [new email] {email1}")       
                elif ch==3:
                    password=input("enter corrent password : ")
                    password1=input("enter new password : ")
                    found=False
                    for i in  data:
                        if i["PASSWORD"]==password:
                            i["PASSWORD"]=password1
                            print(f"update password- {i["PASSWORD"]}")
                            found=True
                            return
                        if found:
                            self.write(data)
                            print("update successfully")
                            
                        else:
                            print("invalid password")
                            with open(error,"a") as file:
                                file.write(f"[str{self.date}] [error] [update password] = {password} [new password] {password1}")
                elif ch==4:
                    number=int(input("enter corrent mobile number : "))
                    number1=int(input("enter new mobile number : "))
                    for i in  data:
                        if i["NUMBER"]==number:
                            i["NUMBER"]=number1
                            print(f"update number - {i["NUMBER"]}")
                            self.write(data)
                        return   
                    else:
                        self.write(data)
                        print("invalid number")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [update number] = {number} [new number] {number1}")
                elif ch==5:
                    print("thank you")
                    break

                else:
                    print("invalid")
        except Exception as e:
                print("error",e)
            

    def delete(self):
        try:
            data=self.read()
        
            print("\n======== DELETE =========")
            email=input("enter you email : ")
            found=False
                
            for i in data:
                if i["EMAIL"]==email:
                    data.remove(i)
                    found=True
                if found:
                    self.write(data)
                    print("delete successfully")
                    
                else:
                    print("invalid ")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [update id or role] = {email}")
        except Exception as e:
                            print("error",e)
    def search(self):
        try:
            data=self.read()
            name=input("ENTER NAME : ")
            while True:
                id=input("ENTER ID :")
                if id.isdigit():
                    admin_id=int(id)
                    break
            for i in data:
                if i["NAME"]==name and i["ID"]==admin_id:
                    print(i)
                    return
                else:
                    print("DATA NOT FOUND")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [update name] = {name} {id}")
        except Exception as e:
                            print("error",e)
    def view(self):
        try:
            data=self.read()
            print("============: Staff detail :============")
            print(data)
        except Exception as e:
            print("error",e)

    def staff_dashbourd(self):
        try:
            while True:
                    print("=========================")
                    print("|       1 : UPDATE      |")
                    print("|       2 : SEARCH      |")
                    print("|       3 : DELETE      |")
                    print("|       4 : EXIT        |")
                    print("=========================")
                    choice=input("ENTER CHOICE : ")
                    if choice=="1":
                        obj=Staff()
                        obj.update()
                    elif choice=="2":
                        obj=Staff()
                        obj.search()
                    elif choice=="3":
                        obj=Staff()
                        obj.delete()
                    elif choice=="4":
                        print("=========: THANKS TO VISIT :=========")
                        break
                    else:
                        print("INVALID CHOICE") 
        except Exception as e:
                            print("error",e)
class Staff_login(Staff):   
    def staff_login(self):
        try:
            data=self.read()
            
            email=input("enter email : ")
            password=input("eter password : ")
            
            for i in data:
                if i["EMAIL"]==email and i["PASSWORD"]==password:
                    self.write(data)
                    print("LOGIN SUCCESSFULLY")
                    return
                
            else:
                print("invalid email or password")
                with open(error,"a") as file:
                    file.write(f"[str{self.date}] [error] [update name] = {email,password}")
        except Exception as e:
            print("error",e)        