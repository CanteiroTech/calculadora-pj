from fastapi import FastAPI

from src.api.common import common_router
from src.core import config


def get_app() -> FastAPI:
    app = FastAPI(**config)
    app.include_router(common_router)
    return app


app = get_app()
