from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import Room
from mysite.database.schema import RoomInputSchema, RoomOutSchema


room_router = APIRouter(prefix='/room', tags=['Room'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@room_router.post('/', response_model=RoomOutSchema)
async def create_room(room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = Room(**room.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db


@room_router.get('/', response_model=List[RoomOutSchema])
async def list_room(db: Session = Depends(get_db)):
    return db.query(Room).all()


@room_router.get('/{room_id}', response_model=RoomOutSchema)
async def detail_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(detail='Мындай room жок', status_code=400)
    return room


@room_router.put('/{room_id}', response_model=dict)
async def update_room(room_id: int, room: RoomInputSchema, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(detail='Мындай room жок', status_code=400)

    for k, v in room.dict().items():
        setattr(room_db, k, v)

    db.commit()
    db.refresh(room_db)
    return {'message': 'Room озгорулду'}


@room_router.delete('/{room_id}', response_model=dict)
async def delete_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(detail='Мындай room жок', status_code=400)
    db.delete(room)
    db.commit()
    return {'message': 'Room удалит болду'}
