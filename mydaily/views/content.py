from flask import Blueprint, render_template, request, redirect, url_for, session
import os
from ..controllers import logout,_kaydet,_temizle,_ekle,_sil,_open,change_data
import pandas as pd


content_bp = Blueprint("content",__name__,"../templates")



@content_bp.route('/', methods=['GET'])
def view_content():
    if os.path.getsize("./database/opened.csv") > 40:
        _user = pd.read_csv("./database/opened.csv").iloc[0,2]
        session["_user"] = _user
        datelist = os.listdir(f"./database/{_user}")
        contentday = request.args.get("contentday","")
        _selected = request.args.get("_selected","")
        try:
            if _selected != "" and contentday != "":
                file = f"./database/{_user}/{_selected}"
                with open(file,"r",encoding="utf-8") as f:
                    contentday = f.read()
        except:
            pass
        return render_template("content.html",_user=_user,datelist=datelist,contenttext=contentday,choice=_selected)
    else:
        return redirect(url_for("auth.login"))
    
@content_bp.route('/', methods=['POST'])
def _view_content():
    mybtn = request.form.get("btn")
    contentday = request.form.get("contentday","default değer")
    _selected = request.form.get("choice")
    
    if mybtn == "logout":
        if logout():
            return redirect(url_for("auth.login"))
    if mybtn == "back":
        return redirect(url_for("content.view_content",contentday=contentday,_selected=_selected))
        
    elif mybtn == "settings":
        return redirect(url_for("content.view_settings"))
   
    elif mybtn == "kaydet":
    
        if _kaydet(_selected,contentday): 
            pass
    elif mybtn == "temizle":
        contentday = _temizle()
    elif mybtn == "open":
        if _selected == None:
            _date = request.form.get("tarih","")
            _selected = _date + ".txt"
        contentday = _open(_selected)
    elif mybtn == "ekle":
        _date = request.form.get("tarih","")
        _selected = _date + ".txt"
        if _date != "":
            contentday= _ekle(_date)
            
    elif mybtn == "sil":
        
        if _sil(_selected):
            pass
    return redirect(url_for("content.view_content",contentday=contentday,_selected=_selected))
    





@content_bp.route('/settings', methods=['GET', 'POST'])
def view_settings():
    if os.path.exists("./database/opened.csv"):
        mybtn = request.form.get("degistir")
        
        if mybtn == "name":
            change_data(request.form.get("name"),0)
        elif mybtn == "surname":
            change_data(request.form.get("surname"),1)
        elif mybtn == "username":
            change_data(request.form.get("username"),2)
        elif mybtn == "email":
            change_data(request.form.get("email"),3)
        elif mybtn == "password":
            op = request.form.get("oldpassword")
            np = request.form.get("newpassword")
            ap = request.form.get("againpassword")
            if ap == np:
                change_data(np,4,op)
        
        
        return render_template("settings.html")
    else:
        return redirect(url_for("auth.login"))
