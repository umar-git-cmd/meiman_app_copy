from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from meiman_copy_app.database.db import SessionLocal
from meiman_copy_app.database.models import MeimanHouseImage
from meiman_copy_app.database.schema import MeimanHouseImageOutScheme, MeimanHouseImageInputScheme
from typing import List


meiman_house_image_router = APIRouter(prefix='/meiman-house-images', tags=['MeimanHouseImage'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@meiman_house_image_router.post('/', response_model=MeimanHouseImageOutScheme)
async def create_meiman_house_image(meiman_house_image: MeimanHouseImageInputScheme, db: Session = Depends(get_db)):
    meiman_house_image_db = MeimanHouseImage(**meiman_house_image.dict())
    db.add(meiman_house_image_db)
    db.commit()
    db.refresh(meiman_house_image_db)
    return meiman_house_image_db

@meiman_house_image_router.get('/', response_model=List[MeimanHouseImageOutScheme])
async def list_meiman_house_image(db: Session = Depends(get_db)):
    return db.query(MeimanHouseImage).all()

@meiman_house_image_router.get('/{meiman_house_image_id}/', response_model=MeimanHouseImageOutScheme)
async def detail_meiman_house_image(meiman_house_image_id: int, db: Session = Depends(get_db)):
    meiman_house_image_db = db.query(MeimanHouseImage).filter(MeimanHouseImage.id == meiman_house_image_id).first()
    if not meiman_house_image_db:
        raise HTTPException(status_code=404, detail='id not found')
    return meiman_house_image_db

@meiman_house_image_router.put('/{meiman_house_image_id}/', response_model=dict)
async def update_meiman_house_image(meiman_house_image_id: int, meiman_house_image: MeimanHouseImageInputScheme, db: Session = Depends(get_db)):
    meiman_house_image_db = db.query(MeimanHouseImage).filter(MeimanHouseImage.id == meiman_house_image_id).first()
    if not meiman_house_image_db:
        raise HTTPException(status_code=404, detail='id not found')
    for key, value in meiman_house_image.dict().items():
        setattr(meiman_house_image_db, key, value)
    db.commit()
    db.refresh(meiman_house_image_db)
    return {'message': 'success updated'}

@meiman_house_image_router.delete('/{meiman_house_image_id}/', response_model=dict)
async def delete_meiman_house_image(meiman_house_image_id: int, db: Session = Depends(get_db)):
    meiman_house_image_db = db.query(MeimanHouseImage).filter(MeimanHouseImage.id == meiman_house_image_id).first()
    if not meiman_house_image_db:
        raise HTTPException(status_code=404, detail='id not found')
    db.delete(meiman_house_image_db)
    db.commit()
    return {'message': 'success deleted'}