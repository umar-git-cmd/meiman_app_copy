from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from meiman_copy_app.database.db import SessionLocal
from meiman_copy_app.database.models import MeimanHouses
from meiman_copy_app.database.schema import MeimanHousesOutSchema, MeimanHousesInputSchema
from typing import List


meiman_house_router = APIRouter(prefix='/meiman-houses', tags=['MeimanHouse'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@meiman_house_router.post('/', response_model=MeimanHousesOutSchema)
async def create_meiman_house(meiman_house: MeimanHousesInputSchema, db: Session = Depends(get_db)):
    meiman_house_db = MeimanHouses(**meiman_house.dict())
    db.add(meiman_house_db)
    db.commit()
    db.refresh(meiman_house_db)
    return meiman_house_db

@meiman_house_router.get('/', response_model=List[MeimanHousesOutSchema])
async def list_meiman_house(db: Session = Depends(get_db)):
    return db.query(MeimanHouses).all()

@meiman_house_router.get('/{meiman_house_id}/', response_model=MeimanHousesOutSchema)
async def detail_meiman_house(meiman_house_id: int, db: Session = Depends(get_db)):
    meiman_house_db = db.query(MeimanHouses).filter(MeimanHousesOutSchema.id == meiman_house_id).first()
    if not meiman_house_db:
        raise HTTPException(status_code=404, detail='id not found')
    return meiman_house_db

@meiman_house_router.put('/{meiman_house_id}/', response_model=dict)
async def update_meiman_house(meiman_house_id: int, meiman_house: MeimanHousesInputSchema, db: Session = Depends(get_db)):
    meiman_house_db = db.query(MeimanHouses).filter(MeimanHousesOutSchema.id == meiman_house_id).first()
    if not meiman_house_db:
        raise HTTPException(status_code=404, detail='id not found')
    for key, value in meiman_house.dict().items():
        setattr(meiman_house_db, key, value)
    db.commit()
    db.refresh(meiman_house_db)
    return {'message': 'success updated'}

@meiman_house_router.delete('/{meiman_house_id}/', response_model=dict)
async def delete_meiman_house(meiman_house_id: int, db: Session = Depends(get_db)):
    meiman_house_db = db.query(MeimanHouses).filter(MeimanHousesOutSchema.id == meiman_house_id).first()
    if not meiman_house_db:
        raise HTTPException(status_code=404, detail='id not found')
    db.delete(meiman_house_db)
    db.commit()
    return {'message': 'success deleted'}