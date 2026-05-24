import importlib
from pathlib import Path

from fastapi import APIRouter, FastAPI


def load_routes_plugin(app: FastAPI, base_path_str: str = "src/api/v1", version_prefix: str = ""):
    """Scans directories for 'routes.py' files and includes them in the FastAPI app based on base path.

    Args:
        app (FastAPI): The FastAPI application instance.
        base_path_str (str): The base path to scan for 'routes.py' files.
        version_prefix (str): The URL prefix for the versioned API.
    """

    version_router = APIRouter(prefix=version_prefix) if version_prefix else APIRouter()

    base_path = Path(base_path_str)

    for module_dir in base_path.iterdir():
        if module_dir.is_dir() and not module_dir.name.startswith("__"):
            routes_file = module_dir / "routes.py"

            if routes_file.exists():
                module_name = f"{base_path_str.replace('/', '.')}.{module_dir.name}.routes"
                module = importlib.import_module(module_name)
                router = getattr(module, "router", None)

                if router and isinstance(router, APIRouter):
                    version_router.include_router(router, prefix=f"/{module_dir.name}")

    app.include_router(version_router)
