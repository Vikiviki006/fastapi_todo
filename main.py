from fastapi import FastAPI,Depends,HTTPException
from schemas import TodCreate,Todo,TodoBase
from sqlalchemy.orm import Session
from database import SessionLocal,Base,engine
from models import to_do

Base.metadata.create_all(bind = engine)


app = FastAPI()

#depends db
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#post - create to do
@app.post('/todo',response_model=Todo)
def create(todo:TodCreate,db:Session = Depends(get_db)):
    db_todo = to_do(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

#fetch all datas
@app.get('/todo',response_model=list[Todo])
def dis(db:Session = Depends(get_db)):
    return db.query(to_do).all()

@app.get('/spec_val/{id}',response_model=Todo)
def spec_td(id:int,db:Session = Depends(get_db)):
    todo = db.query(to_do).filter(to_do.id == id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="NO DATA FOUND")
    else:
        return todo
    
    
    
@app.put("/todo/{id}",response_model=Todo)
def update_td(id:int,update:TodCreate,db:Session = Depends(get_db)):
    todo = db.query(to_do).filter(to_do.id == id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="THERE IS NO DATA TO UPDATE")
    else:
        for key,val in update.dict().items():
            setattr(todo,key,val)
        db.commit()
        db.refresh(todo)
        return todo
        
    
@app.delete('/del_val/{id}',response_model=Todo)
def del_td(id:int,db:Session = Depends(get_db)):
    todo = db.query(to_do).filter(to_do.id == id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="NO DATA FOUND")
    db.delete(todo)
    db.commit()
    # db.refresh(todo)
    # return db.query(to_do).all()
    return todo

    
    
    