from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

import connectabdsqlite
from connectabdsqlite import Base, SessionLocal, engine
from models import Persona, PersonaCreate, PersonaOut, PersonaUpdate

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/personas", response_model=list[PersonaOut])
def read_personas(db: Session = Depends(get_db)):
    return db.query(Persona).order_by(Persona.id.desc()).all()

@app.post("/api/personas", response_model=PersonaOut)
def create_persona(persona: PersonaCreate, db: Session = Depends(get_db)):
    db_persona = Persona(nombre=persona.nombre, edad=persona.edad, email=persona.email)
    db.add(db_persona)
    db.commit()
    db.refresh(db_persona)
    return db_persona

@app.put("/api/personas/{persona_id}", response_model=PersonaOut)
def update_persona(persona_id: int, persona: PersonaUpdate, db: Session = Depends(get_db)):
    db_persona = db.query(Persona).filter(Persona.id == persona_id).first()
    if db_persona is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    db_persona.nombre = persona.nombre
    db_persona.edad = persona.edad
    db_persona.email = persona.email
    db.commit()
    db.refresh(db_persona)
    return db_persona

@app.delete("/api/personas/{persona_id}")
def delete_persona(persona_id: int, db: Session = Depends(get_db)):
    db_persona = db.query(Persona).filter(Persona.id == persona_id).first()
    if db_persona is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    db.delete(db_persona)
    db.commit()
    return JSONResponse(content={"detail": "Persona eliminada"})
