import os
from typing import Any

os.environ["TZ"] = os.getenv("TZ", "America/Sao_Paulo")

app_config: dict[str, Any] = {
    "title": "Calculadora PJ",
    "version": "0.0.0",
    "summary": "Calculadora que orienta a pessoa jurídica em contraste com o CLT.",
}
