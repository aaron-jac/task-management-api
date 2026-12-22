import logging

from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger("task_api")


async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError
):
    logger.error(
        "Database operation failed",
        exc_info=exc
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error"
        }
    )