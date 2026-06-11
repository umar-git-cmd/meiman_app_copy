from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from meiman_copy_app.database.db import SessionLocal
from meiman_copy_app.database.models import Region
from meiman_copy_app.database.schema import RegionOutSchema, RegionInputSchema
from typing import List


region_router = APIRouter(prefix='/regions', tags=['Region'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@region_router.post('/', response_model=RegionOutSchema)
async def create_region(region: RegionInputSchema, db: Session = Depends(get_db)):
    region_db = Region(**region.dict())
    db.add(region_db)
    db.commit()
    db.refresh(region_db)
    return region_db

@region_router.get('/', response_model=List[RegionOutSchema])
async def list_region(db: Session = Depends(get_db)):
    return db.query(Region).all()

@region_router.get('/{region_id}/', response_model=RegionOutSchema)
async def detail_region(region_id: int, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(status_code=404, detail='id not found')
    return region_db

@region_router.put('/{region_id}/', response_model=dict)
async def update_region(region_id: int, region: RegionInputSchema, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(status_code=404, detail='id not found')
    for key, value in region.dict().items():
        setattr(region_db, key, value)
    db.commit()
    db.refresh(region_db)
    return {'message': 'success updated'}

@region_router.delete('/{region_id}/', response_model=dict)
async def delete_region(region_id: int, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(status_code=404, detail='id not found')
    db.delete(region_db)
    db.commit()
    return {'message': 'success deleted'}