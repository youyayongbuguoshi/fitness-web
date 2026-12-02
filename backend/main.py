import uvicorn

from app.app import app
from core.config import settings


def main() -> None:
    uvicorn.run(
        "app.app:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.is_development,
    )


if __name__ == "__main__":
    main()
