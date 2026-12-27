from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import SessionLocal, engine

# Cria as tabelas caso não existam
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()

@app.post('/estudantes/', response_model=schemas.EstudanteResponse)
def create_estudante(estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
  db_estudante = models.Estudante(**estudante.model_dump())
  db.add(db_estudante)
  db.commit()
  db.refresh(db_estudante)
  return db_estudante

@app.get('/estudantes/', response_model= List[schemas.EstudanteResponse])
def read_estudantes(db: Session = Depends(get_db)):
  estudantes = db.query(models.Estudante).all()
  return estudantes

@app.post('/matriculas/', response_model=schemas.MatriculaResponse)
def create_matricula(matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
  db_matricula = models.Matriculas(**matricula.model_dump())
  db.add(db_matricula)
  db.commit()
  db.refresh(db_matricula)
  return db_matricula

@app.get('/matriculas/', response_model= List[schemas.MatriculaResponse])
def read_matriculas(db: Session = Depends(get_db)):
  matriculas = db.query(models.Matriculas).all()
  return matriculas