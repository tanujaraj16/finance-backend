from fastapi import FastAPI, HTTPException
from database import Base, engine, SessionLocal
from models import Transaction

app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()


role = "admin"


@app.get("/")
def home():
    return {"message": "Backend working"}


# ✅ Create transaction
@app.post("/transactions")
def create_transaction(data: dict):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Not allowed")

    db = get_db()
    tx = Transaction(**data)
    db.add(tx)
    db.commit()
    return {"message": "Transaction added"}


# ✅ Get transactions
@app.get("/transactions")
def get_transactions():
    db = get_db()
    return db.query(Transaction).all()


# ✅ Delete
@app.delete("/transactions/{id}")
def delete_transaction(id: int):
    db = get_db()
    tx = db.query(Transaction).filter(Transaction.id == id).first()

    if not tx:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(tx)
    db.commit()
    return {"message": "Deleted"}


# ✅ Summary
@app.get("/summary")
def summary():
    db = get_db()
    data = db.query(Transaction).all()

    income = sum(t.amount for t in data if t.type == "income")
    expense = sum(t.amount for t in data if t.type == "expense")

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    }