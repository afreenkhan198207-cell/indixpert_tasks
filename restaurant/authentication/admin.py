import os
import json
import datetime
import uuid
path=r"C:\Users\AFREEN\Desktop\assignment\restaurant\database\users.json"
path1=r"C:\Users\AFREEN\Desktop\assignment\restaurant\log\data.log"
admin=os.path.join(path)
error=os.path.join(path1)

class Admin:
    def __init__(self):
        
            self.date=datetime.datetime.now()
            self.admin_id=int(uuid.uuid4().hex[:4],16)
    def read(self):
        with open(admin,"r") as file:
            data=json.load(file)
            return data
    def write(self,data):
        with open(admin,"w") as file:
            json.dump(data,file,indent=4)
    
    def signup(self):
        try:
            data=self.read()
            admin_data={}
            print("\n========: admin regstration :========")
            while True:
                name=input("enter admin's name : ")
                if len(name)>2:
                    break
                else:
                    print("invalid name")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [name] {name}\n")
            while True:
                email=input("enter admin's email : ")
                if "@" in email and email.endswith("gmail.com"):
                    break
                for i in data:
                    if i["admin_email"]==email:
                        print("email is already registered")
                        # else:
                        #     print("invalid email")
                        #     with open(error,"a") as file:
                    #         file.write(f"[str{self.date}] [error] [email] {email}\n")
                    else:
                       print("please try again")                    
            while True:
                password=input("enter admin's password : ")
                if len(password)>=6 and password.isalnum():
                    break
                else:
                    print("invalid password")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [password] {password}\n")
                    
            admin_id=self.admin_id
            role="admin"
            admin_data={
                "admin_name":name,
                "admin_email":email,
                "admin_password":password,
                "admin_id":admin_id,
                "role":role
            }
        
            data.append(admin_data)
            self.write(data)
            print("===============================")
            print("admin's data save successfully")
            print("===============================")
        except Exception as e:
            print("error",e)

    def update(self):
        try:
            data=self.read()
            while True:
                print("=======: choose from menu :=======")
                print("1 : name")
                print("2 : email")
                print("3 : password")
                print("4 : exit")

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
                        if i["admin_name"]==name:
                            i["admin_name"]=name1
                            print(f"update name - {i["admin_name"]}")
                            found=True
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
                        if i["admin_email"]==email:
                            i["admin_email"]=email1
                            print(f"update email - {i["email"]}")
                            found=True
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
                        if i["admin_password"]==password:
                            i["admin_password"]=password1
                            print(f"update password - {i["password"]}")
                            found=True
                        if found:  
                            self.write(data)
                            print("update successfully")
                        else:
                            print("invalid password")
                            with open(error,"a") as file:
                                file.write(f"[str{self.date}] [error] [update password] = {password} [new password] {password1}")
                elif ch==4:
                    print("thank you")
                    break
                else:
                    print("invalid")
        except Exception as e:
                print("error",e)
        def delete(self):
            try:
                data=self.read()
                while True:
                    print("\n======== DELETE =========")
                    email=input("enter you email : ")
                    password=input("enter password : ")
                    found=False
                    for i in data:
                        if i["admin_email"]==email and i["admin_password"]==password:
                            data.remove(i)
                            found=True
                            
                        if found:
                            self.write(data)
                            print("delete successfully")
                        return
                    else:
                        print("invalid id or role")
                        with open(error,"a") as file:
                            file.write(f"[str{self.date}] [error] [update name] = {email}")
            except Exception as e:
                ("error",e)
    def search(self):
        try:
            data=self.read()
            name=input("ENTER NAME : ")
            while True:
                id=input("ENTER ID :")
                if id.isdigit():
                    admin_id=int(id)
                    break
            found=False
            for i in data:
                if i["admin_name"]==name and i["admin_id"]==admin_id:
                    print(i)
                    found=True
                    return
                if found:
                    self.write(data)
                else:
                    print("DATA NOT FOUND")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] [update name] = {name} {id}")
        except Exception as e:
                    print("error",e)

    
class Admin_login(Admin):
    try:
        def admin_login(self):
            data=self.read()
            
            email=input("enter email : ")
            password=input("eter password : ")
        
            for i in data:
                if i["admin_email"]==email and i["admin_password"]==password :
                    self.write(data)
                    
            else:
                print("invalid email or password")
                with open(error,"a") as file:
                    file.write(f"[str{self.date}] [error] [update name] = {email,password}")
        def menu(self):
            while True:
                print("=========================")
                print("|       1 : UPDATE      |")
                print("|       2 : SEARCH      |")
                print("|       3 : DELETE      |")
                print("|       4 : EXIT        |")
                print("=========================")
                choice=input("ENTER CHOICE : ")
                if choice=="1":
                    
                    self.update()
                elif choice=="2":
                    self.search()
                elif choice=="3":
                    self.delete()
                elif choice=="4":
                    print("=========: THANKS TO VISIT :=========")
                    break
                else:
                    print("INVALID CHOICE")
    except Exception as e:
        print("error",e)