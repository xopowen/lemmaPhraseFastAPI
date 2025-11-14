#!/usr/bin/env python3
"""
Скрипт для запуска сервера в продакшене.
Используйте: python run_server.py
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        workers=4,  # Количество воркеров для продакшена
        access_log=True,
        reload=False  # Отключаем reload для продакшена
    )
