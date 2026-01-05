from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
import os
from dotenv import load_dotenv


load_dotenv()

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    with app.app_context():
      db.create_all()

    # Import des modèles ici
    
    # Créer l'utilisateur test dans le contexte de l'application
   
    # Enregistrement des blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
     

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
  

    return app
