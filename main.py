from fastapi import FastAPI, Depends
from schemas import Expenses as ExpensesSchema
from models import Expense as ExpenseModel
from database import SessionLocal, engine, Base
from sqlalchemy.orm import Session

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {'message':'root'}

@app.get("/expenses")
def get_expenses(db: Session = Depends(get_db)):
    expenses = db.query(ExpenseModel).all()
    return {'expenses':expenses}

@app.post("/add-exp")
def add_expense(exp:ExpensesSchema, db: Session = Depends(get_db)):
    expense_info = ExpenseModel(**exp.model_dump())
    db.add(expense_info)
    db.commit()
    db.refresh(expense_info)
    return expense_info

@app.put("/expenses/{expense_id}")
def update_expense(exp_id:int, exp:ExpensesSchema, db: Session = Depends(get_db)):
    the_exp = db.query(ExpenseModel).filter(ExpenseModel.id == exp_id).first()
    if the_exp:
        if the_exp is not None:
            the_exp.amount = exp.amount

        if the_exp is not None:
            the_exp.item = exp.item

    db.commit()
    db.refresh(the_exp)
    return the_exp

@app.delete("/expenses/{expense_id}")
def delete_exp(exp_id:int, db: Session = Depends(get_db)):
    the_exp = db.query(ExpenseModel).filter(ExpenseModel.id == exp_id).first()
    if the_exp:
        db.delete(the_exp)
        db.commit()
        return {"message" : "Expense Deleted"}

@app.get("/total")
def get_total(db: Session = Depends(get_db)):
    total_exp = db.query(ExpenseModel).with_entities(func.sum(ExpenseModel.amount)).scalar()
    return {"total_expense": total_exp}







