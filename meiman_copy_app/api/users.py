from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from meiman_copy_app.database.db import SessionLocal
from meiman_copy_app.database.models import UserProfile
from meiman_copy_app.database.schema import UserProfileOutSchema, UserProfileInputSchema
from typing import List




user_router = APIRouter(prefix='/users', tags=['UserProfile'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# @user_router.post('/', response_model=UserProfileOutSchema)
# async def create_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):
#     user_db = UserProfile(**user.dict())
#     db.add(user_db)
#     db.commit()
#     db.refresh(user_db)
#     return user_db

@user_router.get('/', response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@user_router.get('/{user_id}/', response_model=UserProfileOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user_db:
        raise HTTPException(status_code=404, detail='id not found')
    return user_db


@user_router.put('/{user_id}/', response_model=dict)
async def update_user(user_id: int, user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=404, detail='id not found')
    for key, value in user.dict().items():
        setattr(user_db, key, value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'success updated'}


@user_router.delete('/{user_id}/', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=404, detail='id not found')
    db.delete(user_db)
    db.commit()
    return {'message': 'success deleted'}




