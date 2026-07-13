from datetime import date, datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import auth, models, schemas
from app.database import get_db


router = APIRouter()


@router.post("/routines", response_model=schemas.RoutineRead, status_code=status.HTTP_201_CREATED)
def create_routine(
    payload: schemas.RoutineCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
) -> models.Routine:
    routine = models.Routine(
        user_id=current_user.id,
        title=payload.title,
        description=payload.description,
        routine_date=payload.routine_date,
    )
    db.add(routine)
    db.commit()
    db.refresh(routine)
    return routine


@router.get("/routines", response_model=list[schemas.RoutineRead])
def list_routines(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
    routine_date: date | None = None,
    is_completed: bool | None = None,
) -> list[models.Routine]:
    query = db.query(models.Routine).filter(models.Routine.user_id == current_user.id)
    if routine_date:
        query = query.filter(models.Routine.routine_date == routine_date)
    if is_completed is not None:
        query = query.filter(models.Routine.is_completed == is_completed)
    return query.order_by(models.Routine.routine_date.desc(), models.Routine.id.desc()).all()


@router.get("/routines/{routine_id}", response_model=schemas.RoutineRead)
def get_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
) -> models.Routine:
    routine = (
        db.query(models.Routine)
        .filter(models.Routine.id == routine_id, models.Routine.user_id == current_user.id)
        .first()
    )
    if routine is None:
        raise HTTPException(status_code=404, detail="Routine not found")
    return routine


@router.put("/routines/{routine_id}", response_model=schemas.RoutineRead)
def update_routine(
    routine_id: int,
    payload: schemas.RoutineUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
) -> models.Routine:
    routine = (
        db.query(models.Routine)
        .filter(models.Routine.id == routine_id, models.Routine.user_id == current_user.id)
        .first()
    )
    if routine is None:
        raise HTTPException(status_code=404, detail="Routine not found")

    updates = payload.model_dump(exclude_unset=True)
    if "title" in updates:
        routine.title = payload.title
    if "description" in updates:
        routine.description = payload.description
    if "routine_date" in updates:
        routine.routine_date = payload.routine_date
    if "is_completed" in updates:
        routine.is_completed = payload.is_completed
        routine.completed_at = datetime.now(timezone.utc) if payload.is_completed else None

    db.commit()
    db.refresh(routine)
    return routine


@router.patch("/routines/{routine_id}/complete", response_model=schemas.RoutineRead)
def complete_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
) -> models.Routine:
    routine = (
        db.query(models.Routine)
        .filter(models.Routine.id == routine_id, models.Routine.user_id == current_user.id)
        .first()
    )
    if routine is None:
        raise HTTPException(status_code=404, detail="Routine not found")

    routine.is_completed = True
    routine.completed_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(routine)
    return routine


@router.delete("/routines/{routine_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_routine(
    routine_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
) -> None:
    routine = (
        db.query(models.Routine)
        .filter(models.Routine.id == routine_id, models.Routine.user_id == current_user.id)
        .first()
    )
    if routine is None:
        raise HTTPException(status_code=404, detail="Routine not found")

    db.delete(routine)
    db.commit()
