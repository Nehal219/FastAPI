from fastapi import HTTPException, status, Request
from sqlalchemy.orm import Session
from pwdlib import PasswordHash
from datetime import datetime, timedelta
from src.user.dtos import UserSchema, LoginSchema
from src.user.models import UserModel
from src.utils.settings import settings
import jwt
from jwt.exceptions import InvalidTokenError


password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)



def register(body:UserSchema, db:Session):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists...")
    
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists...")
    
    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name = body.name,
        username = body.username,
        hash_password = hash_password,
        email = body.email,
        mobile = body.mobile
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login(body:LoginSchema, db:Session):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not is_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Username doesn't exist...")
    
    if not verify_password(body.password, is_user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Wrong Password...")
    
    exp_time = datetime.now() + timedelta(minutes=settings.EXP_TIME)

    token = jwt.encode({"_id":is_user.id, "exp":exp_time.timestamp()},
                       settings.SECRET_KEY,
                       algorithm=settings.ALGORITHM)
    
    return {"token":token}


def is_auth(request:Request, db:Session):
    try:
        token = request.headers.get("authorization")

        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token MISSING...")
        
        token = token.split(" ")[-1]

        data = jwt.decode(token,
                          settings.SECRET_KEY,
                          algorithms=[settings.ALGORITHM])
        
        user_id = data.get("_id")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are NOT AUTHORIZED...")
        
        return user

    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are NOT AUTHORIZED...")
