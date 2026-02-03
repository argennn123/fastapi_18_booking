from datetime import timedelta, datetime
from fastapi import HTTPException, Depends, APIRouter
from mysite.database.models import UserProfile, RefreshToken
from mysite.database.schema import UserProfileInputSchema, UserLoginSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from typing import Optional
from mysite.config import SECRET_KEY, ACCESS_TOKEN_LIFETIME, ALGORITHM, REFRESH_TOKEN_LIFETIME
from jose import jwt


auth_router = APIRouter(prefix='/auth', tags=['Auth'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    return password_context.hash(password)

def verify_password(password, hashed_password):
    return password_context.verify(password, hashed_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta if expires_delta else timedelta(minutes=ACCESS_TOKEN_LIFETIME))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict):
    return create_access_token(data, expires_delta=timedelta(days=REFRESH_TOKEN_LIFETIME))





@auth_router.post('/register/', response_model=dict)
async def register(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.username == user.username).first()
    email_db = db.query(UserProfile).filter(UserProfile.email == user.email).first()
    if user_db or email_db:
        raise HTTPException(detail='Мындай username же email бар', status_code=401)
    new_password = get_password_hash(user.password)
    hash_password = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        username=user.username,
        password=new_password,
        age=user.age,
        user_image=user.user_image,
        phone_number=user.phone_number,
        role=user.role,
        country_id= user.country_id
    )
    db.add(hash_password)
    db.commit()
    db.refresh(hash_password)
    return {'massage': 'Сиз Регистрация Болдунуз'}


@auth_router.post('/login/', response_model=dict)
async def login(user: UserLoginSchema, db: Session=Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.email==user.email).first()
    if not user_db or not verify_password(user.password, user_db.password):
        raise HTTPException(detail='Мындай email жок', status_code=401)
    access_token = create_access_token({"sub": user.email})
    refresh_token = create_refresh_token({"sub": user.email})

    refresh_db = RefreshToken(token=refresh_token, user_id=user_db.id)
    db.add(refresh_db)
    db.commit()

    return {'access_token': access_token, 'refresh_token': refresh_token, 'token_type': 'Bearer'}


@auth_router.post('/logout')
async def logout(refresh_token: str, db: Session=Depends(get_db)):
    stored_token = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()
    if not stored_token:
        raise HTTPException(detail='Маалымат туура эмес', status_code=401)
    db.delete(stored_token)
    db.commit()

    return {'message': 'Сайттан чыктыныз'}


@auth_router.post('/refresh/')
async def refresh(refresh_token: str, db: Session=Depends(get_db)):
    stored_token = db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()
    if not stored_token:
        raise HTTPException(detail='Маалымат туура эмес', status_code=401)
    access_token = create_access_token({"sub": stored_token.id})
    return {'access_token': access_token, 'token_type': 'Bearer'}



