from datetime import date, datetime

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: str | None = None


class RoutineBase(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str | None = None
    routine_date: date = Field(default_factory=date.today)


class RoutineCreate(RoutineBase):
    pass


class RoutineUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = None
    routine_date: date | None = None
    is_completed: bool | None = None


class RoutineRead(BaseModel):
    id: int
    user_id: int
    title: str
    description: str | None
    routine_date: date
    is_completed: bool
    completed_at: datetime | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

