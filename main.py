from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import os

from database import Base, engine, get_db
from model import DBMap
from schemas import MapCreate

load_dotenv()
API_KEY = os.getenv("API_KEY")
app = FastAPI()

Base.metadata.create_all(bind=engine)
def check_api_key(x_api_key:str = Header(default="")):
    if not API_KEY or x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Ungültiger API-Key")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/maps", status_code=201, dependencies=[Depends(check_api_key)])
def create_map(karte: MapCreate, db: Session = Depends(get_db)):
    new_map = DBMap(
        name=karte.name,
        created_at=karte.created_at.isoformat(),
        source=karte.source,
        frame=karte.frame,
        resolution=karte.resolution,
        width=karte.width,
        height=karte.height,
        origin_x=karte.origin_x,
        origin_y=karte.origin_y,
        origin_yaw=karte.origin_yaw,
        data=karte.data
    )

    db.add(new_map)
    db.commit()
    db.refresh(new_map)

    return new_map

@app.get("/maps")
def get_maps(db: Session = Depends(get_db)):
    maps = db.query(DBMap).all()

    result = []

    for karte in maps:
        result.append({
            "id": karte.id,
            "name": karte.name,
            "created_at": karte.created_at,
            "source": karte.source,
            "frame": karte.frame,
            "resolution": karte.resolution,
            "width": karte.width,
            "height": karte.height,
            "origin_x": karte.origin_x,
            "origin_y": karte.origin_y,
            "origin_yaw": karte.origin_yaw
        })

    return result

@app.get("/maps/{id}")
def get_map(id: int, db: Session = Depends(get_db)):
    karte = db.query(DBMap).filter(DBMap.id == id).first()

    if karte is None:
        raise HTTPException(status_code=404, detail="Karte nicht gefunden")

    return karte

@app.delete("/maps/{id}", status_code=204, dependencies=[Depends(check_api_key)])
def delete_map(id: int, db: Session = Depends(get_db)):
    karte = db.query(DBMap).filter(DBMap.id == id).first()

    if karte is None:
        raise HTTPException(status_code=404, detail="Karte nicht gefunden")

    db.delete(karte)
    db.commit()