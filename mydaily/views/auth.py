from flask import Blueprint, render_template, request, redirect, url_for

from ..controllers import ch_log,ch_sign,forget_password
import os

auth_bp = Blueprint("auth",__name__,"../templates")



@auth_bp.route('/login', methods=['GET'])
def login():
    if os.path.getsize("./database/opened.csv") < 40:
        return render_template("auth.html")
    else:
        return redirect(url_for("content.view_content"))
    
@auth_bp.route('/login', methods=['POST'])
def log_in():
    if request.form.get("email2") != None:
        issend = forget_password(request.form.get("email2"))
        return render_template("auth.html",notification=f"mailinizi kontrol edin ve tekrar giriş yapın{issend}")
    elif request.form.get("password2") != None:
        islogin = ch_sign(request.form.get("name"),request.form.get("surname"),request.form.get("email"),request.form.get("password2"))
    else:
        islogin = ch_log(request.form.get("user"),request.form.get("password"))
    if islogin == True:    
        return redirect(url_for("content.view_content"))
    else:
        return render_template("auth.html",notification="kullanıcı adı ya da parola hatalı")
    
    
    