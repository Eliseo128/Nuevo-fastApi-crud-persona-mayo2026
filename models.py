from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import Column, Integer, String

from connectabdsqlite import Base

class Persona(Base):
    __tablename__ = "personas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    edad = Column(Integer, nullable=False)
    email = Column(String(120), unique=True, nullable=False)

class PersonaCreate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    edad: int = Field(..., ge=0, le=120)
    email: EmailStr

class PersonaUpdate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    edad: int = Field(..., ge=0, le=120)
    email: EmailStr

class PersonaOut(BaseModel):
    id: int
    nombre: str
    edad: int
    email: EmailStr

    class Config:
        orm_mode = True
