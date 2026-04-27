import pandas as pd
import random
import os
from .mail import send_mail


def ch_log(user,password):
    df = pd.read_csv("./database/auth.csv")
  
    if "@" in user:
        myacount = df[(df["email"] == user) & (df["password"] == password) ]
    else:
        myacount = df[(df["username"] == user) & (df["password"] == password) ]
    
    if len(myacount) > 0:
        myacount.to_csv("./database/opened.csv", index=False)
        return True
    return False
    

def ch_sign(name,surname,email,password):
    name = name.lower()
    surname = surname.lower()
    df = pd.read_csv("./database/auth.csv")
    
    df2 = pd.DataFrame([[name,surname,name+"-"+surname,email,password]],index=[0],columns=["name","surname","username","email","password"])
    
    df = pd.concat([df,df2],ignore_index=True)
    df.to_csv("./database/auth.csv",index=False)
    df2.to_csv("./database/opened.csv",index=False)
    os.mkdir(f"./database/{name}-{surname}")
    return True
    
def forget_password(email):
    df = pd.read_csv("./database/auth.csv")
    
    if len(df[df["email"] == email])  == 1:
        newpassword = random.randint(100000,1000000)
        df.loc[df["email"] == email,"password"] = "fk" + str(newpassword)
        name =df.loc[df["email"] == email,"name"].iloc[0]
        surname =df.loc[df["email"] == email,"surname"].iloc[0]
        username = df.loc[df["email"] == email,"username"].iloc[0]
        
        df.to_csv("./database/auth.csv",index=False)
        
        _title = "NEW PASSWORD"
        _mesage = f"""
        Dear {name} {surname},\n
        we have sent you new login information.
        You can use our application when you wish.\n
        
        user name: {username}\n
        password: fk{newpassword}\n
        
        Dont share your information other people.\n
        
        hank You  For Coperating"
        """
        send_mail(email,_title,_mesage)
        return True
    else:
       return False 
        
def logout():
    if os.path.getsize("./database/opened.csv") > 40:
        pd.DataFrame(columns=["name","surname","username","email","password"]).to_csv("./database/opened.csv",index=False)
    return True

def change_data(veri,wn,oldveri=""):
    if veri == "":
        return
    if os.path.getsize("./database/opened.csv") > 40:
        df = pd.read_csv("./database/opened.csv")
        df2 = pd.read_csv("./database/auth.csv")
        if wn == 4:
            if df.iloc[0,wn] == oldveri:
                df.iloc[0,wn] = veri
                df2.loc[df2["password"] == oldveri,"password"] = veri
        
        else:
            if wn == 2:
                username =  df.iloc[0,wn]
                os.rename(f"./database/{username}",f"./database/{veri}")
            df.iloc[0,wn] = veri
            df2.loc[df2["password"] == df.loc[0,"password"],df2.columns[wn]] = veri
        df.to_csv("./database/opened.csv",index=False)
        df2.to_csv("./database/auth.csv",index=False)
            
            

