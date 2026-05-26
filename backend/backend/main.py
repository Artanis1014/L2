from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
import uvicorn
from datetime import date

app = FastAPI(title="尼康镜头管理系统")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def init_db():
    conn = sqlite3.connect("lenses.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS lenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            manufacturer TEXT NOT NULL,
            focal_length TEXT NOT NULL,
            release_date TEXT,
            price REAL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()
init_db()

class LensCreate(BaseModel):
    name: str
    manufacturer: str
    focal_length: str
    release_date: str | None = None
    price: float = 0
class LensUpdate(BaseModel):
    name: str | None = None
    manufacturer: str | None = None
    focal_length: str | None = None
    release_date: str | None = None
    price: float | None = None

def db_query(sql: str, params: tuple = ()):
    conn = sqlite3.connect("lenses.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.execute(sql, params)
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows
def db_execute(sql: str, params: tuple = ()):
    conn = sqlite3.connect("lenses.db")
    cursor = conn.execute(sql, params)
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id
@app.get("/lenses")
def list_lenses():
    return db_query("SELECT * FROM lenses ORDER BY id DESC")
@app.post("/lenses", status_code=201)
def create_lens(body: LensCreate):
    name = body.name.strip()
    manufacturer = body.manufacturer.strip()
    if not name:
        raise HTTPException(status_code=400, detail="镜头名称不能为空")
    if not manufacturer:
        raise HTTPException(status_code=400, detail="厂商不能为空")
    lens_id = db_execute(
        "INSERT INTO lenses (name, manufacturer, focal_length, release_date, price) VALUES (?, ?, ?, ?, ?)",
        (name, manufacturer, body.focal_length, body.release_date, body.price),
    )
    return db_query("SELECT * FROM lenses WHERE id = ?", (lens_id,))[0]
@app.get("/lenses/{lens_id}")
def get_lens(lens_id: int):
    rows = db_query("SELECT * FROM lenses WHERE id = ?", (lens_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="镜头不存在")
    return rows[0]
@app.put("/lenses/{lens_id}")
def update_lens(lens_id: int, body: LensUpdate):
    rows = db_query("SELECT * FROM lenses WHERE id = ?", (lens_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="镜头不存在")
    updates = {}
    if body.name is not None:
        updates["name"] = body.name.strip()
    if body.manufacturer is not None:
        updates["manufacturer"] = body.manufacturer.strip()
    if body.focal_length is not None:
        updates["focal_length"] = body.focal_length
    if body.release_date is not None:
        updates["release_date"] = body.release_date
    if body.price is not None:
        updates["price"] = body.price
    if updates:
        set_clause = ", ".join(f"{k} = ?" for k in updates)
        db_execute(
            f"UPDATE lenses SET {set_clause} WHERE id = ?",
            (*updates.values(), lens_id),
        )
    return db_query("SELECT * FROM lenses WHERE id = ?", (lens_id,))[0]
@app.delete("/lenses/{lens_id}", status_code=204)
def delete_lens(lens_id: int):
    rows = db_query("SELECT * FROM lenses WHERE id = ?", (lens_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="镜头不存在")
    db_execute("DELETE FROM lenses WHERE id = ?", (lens_id,))
@app.get("/")
def root():
    return {"message": "尼康镜头管理系统 API", "docs": "/docs"}
if __name__ == '__main__':
    uvicorn.run("main:app", host="127.0.0.1", port=8000,reload = True)
