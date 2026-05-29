import random
import json
import os
import webbrowser
import requests

class Storage:
    def __init__(self):
        if not os.path.exists("code.json"):
            with open("code.json","w") as f:
                json.dump({},f)
    def store(self,code):
        with open("code.json","w") as f:
            json.dump(code,f)
    def load(self):
        with open("code.json") as f:
            return json.load(f)
    def get_url(self,code):
        try:
            codes=self.load()
            url=codes[code]["URL"]
            return url
        except KeyError:
            return False
    def get_data(self):
        return self.load()
    
class Shortener:
    def __init__(self,storage):
        self.storage=storage
    def formatter(self,code,url):
        data=self.storage.get_data()
        data[code]={"URL":url,
                         "views":0}
        self.storage.store(data)
    def view_counter(self,code):
        data=self.storage.get_data()
        data[code]["views"]+=1
        self.storage.store(data)
    def random(self):
        characters="abcdefghijklmnopqrstuvwxyz1234567890"
        data=self.storage.get_data()
        while True:
            code=""
            for i in range(6):
                code+=random.choice(characters)
            if code not in data:
                break
        return code
    def custom(self):
        data=self.storage.get_data()
        while True:
            code=input("RULES:\nNo spaces inbetween the code\nEnter the code for the URL:")
            if " " in code:
                print("Spaces aren't allowed in code")
            else:
                if code not in data:
                    return code
                else:
                    print("Code already exists! Please create another code.")
                
class Browse:
    def visit(self,url):
        webbrowser.open(url)

class App:
    def __init__(self):
        self.storage=Storage()
        self.short=Shortener(self.storage)
        self.browse=Browse()
    def home(self):
        while True:
            choice=input("MENU\n1.Shorten URL\n2.View URLs\n3.Use URL\n4.Most visited site\n5.Exit\nEnter your choice:")
            if choice=="1":
                while True:
                    url=input("Enter the URL:")
                    try:              
                        response=requests.get(url)
                        if response.status_code==200:
                            choice=input("1.Create your own code\n2.Generate random code\nEnter your choice:")
                            if choice=="1":
                                code=self.short.custom()
                                break
                            elif choice=="2":
                                code=self.short.random()
                                break                     
                            else:
                                print("Invalid choice. Only 1,2")  
                        else:
                            print("Error code ",response.status_code)            
                    except requests.exceptions.RequestException:
                        print("Site does not exist!")
                self.short.formatter(code,url)           
            elif choice=="2":
                data=self.storage.get_data()
                print(data)
            elif choice=="3":
                while True:
                    code=input("Enter the shortened code:")
                    url=self.storage.get_url(code)
                    if not url:
                        print("The code does not exist!")
                        break
                    self.browse.visit(url)
                    self.short.view_counter(code)
                    break
            elif choice=="4":
                data=self.storage.get_data().values()
                if not data:
                    print("No data available.")
                else:
                    view_list={}
                    for i in data:
                        url=i["URL"]
                        view_list[url]=i["views"]
                    max_views=max(view_list.values())
                    items=[k for k , v in view_list.items() if v==max_views]
                    sites=", ".join(items)
                    print(sites)
            elif choice=="5":
                print("Exiting.....")
                return
            else:
                print("Invalid choice. Only 1,2,3,4,5")
a=App()
a.home()


            

                    

