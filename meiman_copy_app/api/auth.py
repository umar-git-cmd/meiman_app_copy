from fastapi import APIRouter, Depends, HTTPException
from meiman_copy_app.database.models import UserProfile, Token
from meiman_copy_app.database.schema import UserProfileOutSchema, UserProfileInputSchema, UserLoginSchema
from meiman_copy_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer
from config import (SECRET_KEY, ALGORITHM, ACCESS_TOKEN_LIFETIME, REFRESH_TOKEN_LIFETIME)
from datetime import timedelta, datetime
from typing import Optional
from jose import jwt

pwd_contex = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_schema = OAuth2PasswordBearer(tokenUrl="/auth/login")

auth_router = APIRouter(prefix='/auth', tags=['Auth'])


def get_password_hash(password):
    return pwd_contex.hash(password)


def verify_password(plain_password, hashed_password):
    return pwd_contex.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(ACCESS_TOKEN_LIFETIME)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token(data: dict):
    return create_access_token(data, expires_delta=timedelta(days=REFRESH_TOKEN_LIFETIME))

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@auth_router.post('/register/', response_model=dict)
async def register_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.first_name == user.first_name).first()
    last_name_db = db.query(UserProfile).filter(UserProfile.last_name == user.last_name).first()
    if user_db or last_name_db:
        raise HTTPException(status_code=400, detail='choose other first_name or last_name')

    hash_password = get_password_hash(user.password)

    user_data = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        avatar=user.avatar,
        phone_number=user.phone_number,
        password=hash_password
    )
    db.add(user_data)
    db.commit()
    db.refresh(user_data)
    return {'message': 'success'}


@auth_router.post('/login/', response_model=dict)
async def login(user: UserLoginSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.first_name==user.first_name).first()
    if not user_db or not verify_password(user.password, user_db.password):
        raise HTTPException(status_code=400, detail='wrong first_name or password')
    access_token = create_access_token({'sub': user_db.first_name})
    refresh_token = create_refresh_token({'sub': user_db.first_name})

    token_db = Token(user_id=user_db.id, token=refresh_token)
    db.add(token_db)
    db.commit()

    return {'access_token': access_token, 'refresh_token': refresh_token, 'token_type': 'Bearer'}


@auth_router.post('/logout/', response_model=dict)
async def logout(token: str, db: Session = Depends(get_db)):
    token_db = db.query(Token).filter(Token.token == token).first()

    if not token_db:
        raise HTTPException(status_code=400, detail='not available')

    db.delete(token_db)
    db.commit()

    return {'message': 'success'}

@auth_router.post('/refresh')
async def refresh(token: str, db: Session = Depends(get_db)):
    refresh_db = db.query(Token).filter(Token.token==token).first()
    if not refresh_db:
        raise HTTPException(status_code=404, detail='id not found')
    access_token = create_access_token({'sub': refresh_db.id})
    return {'access token': access_token, 'token_type': 'bearer'}