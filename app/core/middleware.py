import time
from typing import Callable
from app.config import settings
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Middleware для добавления заголовков безопасности."""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        response = await call_next(request)
        
        # Добавляем заголовки безопасности
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        
        return response


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware"""

    async def dispatch(self, request: Request, call_next:Callable) ->Response:
        authKey = request.headers.get('Authorization')
        if authKey == settings.AUTH_KEY:
            return await call_next(request)
        return Response("Unauthorized", status_code=401)
