from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def saludo():
    return "Hola bienvenido a FastAPI!"