from flask import Flask
from flask import render_template,redirect,url_for
from .views import *
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['ENV'] = os.getenv('FLASK_ENV', 'development')
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'True').lower() in ['true', 'on', '1']
app.secret_key = os.getenv('SECRET_KEY', 'fallback_secret_key_for_development')


app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(content_bp, url_prefix='/content')



@app.route("/")
def home():
    return redirect(url_for("auth.login"))
    


