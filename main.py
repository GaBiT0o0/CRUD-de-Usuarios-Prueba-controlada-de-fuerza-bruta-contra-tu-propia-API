from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel
from typing import List, Optional

app = FastAPI()

class User(SQLModel):
    id: Optional[int] = None
    username: str
    password: str
    email: Optional[str] = None
    is_active: bool = True
db_users: List[User] = [
    User(id=1, username="admin", password="asdf", email="admin@test.com", is_active=True),
    User(id=2, username="user1", password="1234", email="user1@test.com", is_active=True)
]
contador_id = 3
# Crear usuario
@app.post("/users")
def create_user(user: User):
    for u in db_users:
        if u.username == user.username:
            raise HTTPException(400, "Usuario ya existe")
    user.id = len(db_users) + 1
    db_users.append(user)
    return user
# Listar usuarios
@app.get("/users")
def get_users():
    return db_users
# Obtener usuario por id
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for u in db_users:
        if u.id == user_id:
            return u
    raise HTTPException(404, "Usuario no encontrado")
# Actualizar usuario (sin password)
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    for u in db_users:
        if u.id == user_id:
            u.username = user.username
            u.email = user.email
            u.is_active = user.is_active
            return u
    raise HTTPException(404, "Usuario no encontrado")
# Eliminar usuario
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for u in db_users:
        if u.id == user_id:
            db_users.remove(u)
            return {"message": "Usuario eliminado"}
    raise HTTPException(404, "Usuario no encontrado")
# Login
@app.post("/login")
def login(user: User):
    for u in db_users:
        if u.username == user.username and u.password == user.password:
            return {"message": "Login exitoso"}
    raise HTTPException(401, "Credenciales incorrectas")