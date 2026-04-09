# API CRUD + Login con FastAPI 
API REST desarrollada con FastAPI que permite gestionar usuarios (CRUD) y autenticación básica. Incluye un script de fuerza bruta para probar el endpoint de login.
# Instalación
```bash
pip install -r requirements.txt
```
# Ejecución
```bash
uvicorn main:app --reload
```
Abrir en navegador:
http://127.0.0.1:8000/docs
# Endpoints
* POST /users → Crear usuario
* GET /users → Listar usuarios
* GET /users/{id} → Obtener usuario
* PUT /users/{id} → Actualizar usuario
* DELETE /users/{id} → Eliminar usuario
* POST /login → Login
# Ejemplo de login
```json
{
  "username": "admin",
  "password": "admin"
}
```
# Script de fuerza bruta
Ejecutar:
```bash
python scripts/brute_force.py
```
# Tecnologías
* FastAPI
* SQLModel
* Uvicorn
* Requests
