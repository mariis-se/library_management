from fastapi import FastAPI

app = FastAPI(title="English School Management System")


@app.get("/")
def home():
    return {"message": "English School Management System is running"}