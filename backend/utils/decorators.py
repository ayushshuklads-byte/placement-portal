from flask_jwt_extended import get_jwt
from functools import wraps 

def role_required(required_role):
    def decorator(fn):
        @wraps(fn) 
        def wrapper(*args, **kwargs):
            role = get_jwt().get("role")

            if role != required_role:
                return {"error": "Unauthorized"}, 403

            return fn(*args, **kwargs)
        return wrapper
    return decorator

def company_required():
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args,**kwargs):
            role = get_jwt().get("role")

            if role != "company":
                return {"error": "Unauthorized"}, 403
            
            return fn(*args,**kwargs)
        return wrapper
    return decorator