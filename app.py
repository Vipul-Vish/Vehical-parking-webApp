from flask import Flask, request, render_template, redirect, flash, url_for, session
from models.model import *


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"]= "sqlite:///vehical.sqlite"
    db.init_app(app)
    app.debug=True
    app.app_context().push()
    return app

app = create_app()
from controllers.controller import *


if __name__ == '__main__':
    
   app.run()
