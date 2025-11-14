from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.config.config import settings
import asyncio
from app.api.v1 import router as api_router_lemma
from app.core import SecurityHeadersMiddleware,AuthMiddleware
from fastapi.middleware.gzip import GZipMiddleware
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",

)
# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Middleware
app.add_middleware(AuthMiddleware)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.include_router(api_router_lemma, prefix=settings.API_V1_STR)


if __name__ == "__main__":
    import uvicorn

    # Запуск сервера для разработки
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        log_level="info"
    )