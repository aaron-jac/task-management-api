from fastapi import FastAPI
from routers.tasks import router
from config import APP_NAME

app = FastAPI(title=APP_NAME)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Task Management API is running"}