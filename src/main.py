from fastapi import FastAPI

from src.api.common import common_router
from src.core import config
from src.core.plugins import load_routes


def get_app() -> FastAPI:
    app = FastAPI(**config)
    app.include_router(common_router)
    load_routes(app)
    return app


app = get_app()
