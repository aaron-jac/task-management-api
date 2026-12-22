from fastapi import FastAPI
from routers.tasks import router
from config import APP_NAME
from sqlalchemy.exc import SQLAlchemyError
from exceptions import database_exception_handler
import logging
import time

from fastapi import Request
from logging_config import configure_logging

configure_logging()

logger = logging.getLogger("task_api")

app = FastAPI(title=APP_NAME)

app.include_router(router)

app.add_exception_handler(
    SQLAlchemyError,
    database_exception_handler
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    logger.info(
        "%s %s | Status: %s | Duration: %.3fs",
        request.method,
        request.url.path,
        response.status_code,
        duration
    )

    return response

@app.get("/")
def root():
    return {"message": "Task Management API is running"}