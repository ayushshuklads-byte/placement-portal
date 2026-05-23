from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_caching import Cache
cache = Cache()
db = SQLAlchemy()
jwt = JWTManager()