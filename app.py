from flask import Flask
app = None #just a placeholder for the app variable, we will initialize it later
from application.database import db
def create_app():  
    app = Flask(__name__)
    app.debug = True 
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///e-dine.sqlite3' 
    db.init_app(app) #
    app.app_context().push()
    return app

app = create_app()
from application.controllers import *
  #because we are importing the app from the current_app, we can import the controllers after creating the app
  #writing like this because controllers.py resides in the application folder, so we need to import it like this
# if __name__ == '__main__':
    
#     with app.app_context():
#         db.create_all()  #here we are creating the database tables, if the database already exists, this code will not do anything, but if the database does not exist, this code will create the database tables
#         Manager = User.query.filter_by(role='manager').first() #here we are checking if the manager user already exists in the database, if it does not exist, we will create it 
#         if Manager is None:
#             Manager = User(username='manager1',email='manager@user.com',password='1234',role='manager')
#             db.session.add(Manager)
#             db.session.commit()
#             print('Manager user created')
# app.run()

if __name__ == "__main__":
  with app.app_context():
    db.create_all()
    Manager = User.query.filter_by(role='manager').first()
    if Manager is None:
      Manager = User(username='manager1',email='manager@user.com',password='1234',role='manager')
      db.session.add(Manager)
      db.session.commit()
      
  app.run()