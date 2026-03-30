from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/data")
def data():
    return {
        "name": "Yaswanth",
        "status": "API working"
    }
