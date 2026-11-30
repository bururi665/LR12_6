import logging
from contextlib import asynccontextmanager

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import models, reports, schemas, services
from .database import Base, engine, get_db
from .security import require_api_key

logger = logging.getLogger("app")
router = APIRouter()


@asynccontextmanager
async def lifespan(_: FastAPI):
    # для SQLite без Alembic (локальный запуск); в Docker схема создаётся миграциями
    if engine.dialect.name == "sqlite":
        Base.metadata.create_all(engine)
    yield


app = FastAPI(title="CRM для отдела продаж", version="1.0.0", lifespan=lifespan)




@app.get("/health", tags=["service"])
def health() -> dict[str, str]:
    return {"status": "ok"}


# ---------- Клиент ----------
@router.post("/clients", response_model=schemas.ParentOut, status_code=201, tags=["clients"],
             dependencies=[Depends(require_api_key)])
def create_parent(body: schemas.ParentIn, db: Session = Depends(get_db)):
    obj = models.Client(**body.model_dump())
    db.add(obj)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "name already exists")
    return obj


@router.get("/clients", response_model=list[schemas.ParentOut], tags=["clients"])
def list_parents(db: Session = Depends(get_db)):
    return db.scalars(select(models.Client).order_by(models.Client.id)).all()


# ---------- основная сущность: CRUD ----------
def _get_or_404(db: Session, item_id: int) -> models.Deal:
    obj = db.get(models.Deal, item_id)
    if obj is None:
        raise HTTPException(404, "not found")
    return obj


def _check_parent(db: Session, parent_id: int) -> None:
    if db.get(models.Client, parent_id) is None:
        raise HTTPException(422, "parent_id does not exist")


@router.get("/deals", response_model=list[schemas.DealOut], tags=["deals"])
def list_items(limit: int = Query(50, ge=1, le=200), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    stmt = select(models.Deal).order_by(models.Deal.id).limit(limit).offset(offset)
    return db.scalars(stmt).all()


@router.post("/deals", response_model=schemas.DealOut, status_code=201, tags=["deals"],
             dependencies=[Depends(require_api_key)])
def create_item(body: schemas.DealIn, db: Session = Depends(get_db)):
    _check_parent(db, body.parent_id)
    obj = models.Deal(**body.model_dump())
    db.add(obj)
    db.commit()
    return obj



@router.get("/deals/forecast/total", tags=["deals"])
def forecast_total(db: Session = Depends(get_db)):
    """Взвешенный прогноз выручки по всей воронке."""
    rows = db.execute(select(models.Deal.amount, models.Deal.stage, models.Deal.probability)).all()
    return {"forecast": services.forecast([(a, s, p) for a, s, p in rows])}


@router.get("/deals/{item_id}", response_model=schemas.DealOut, tags=["deals"])
def get_item(item_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, item_id)


@router.put("/deals/{item_id}", response_model=schemas.DealOut, tags=["deals"],
            dependencies=[Depends(require_api_key)])
def update_item(item_id: int, body: schemas.DealIn, db: Session = Depends(get_db)):
    obj = _get_or_404(db, item_id)
    _check_parent(db, body.parent_id)
    for key, value in body.model_dump().items():
        setattr(obj, key, value)
    db.commit()
    return obj


@router.delete("/deals/{item_id}", status_code=204, tags=["deals"],
               dependencies=[Depends(require_api_key)])
def delete_item(item_id: int, db: Session = Depends(get_db)):
    db.delete(_get_or_404(db, item_id))
    db.commit()


# ---------- дочерняя сущность ----------
@router.post("/deals/{item_id}/activities", response_model=schemas.ActivityOut, status_code=201,
             tags=["activities"], dependencies=[Depends(require_api_key)])
def add_child(item_id: int, body: schemas.ActivityIn, db: Session = Depends(get_db)):
    _get_or_404(db, item_id)
    obj = models.Activity(deal_id=item_id, **body.model_dump())
    db.add(obj)
    db.commit()
    return obj


@router.get("/deals/{item_id}/activities", response_model=list[schemas.ActivityOut], tags=["activities"])
def list_children(item_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, item_id).children


@router.get("/reports/top", tags=["reports"])
def top_report(db: Session = Depends(get_db)):
    """Клиенты с максимальной суммой выигранных сделок"""
    return reports.run_report(db)


app.include_router(router)
