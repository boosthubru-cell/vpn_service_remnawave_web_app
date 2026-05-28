from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

import uvicorn

import asyncio
import os

from config import load_config, Config

import routes


config: Config = load_config()

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["get", "post"],
    allow_headers=["*"],
)


# Путь к вашей папке сборки React (обычно 'dist' для Vite или 'build' для CRA)
frontend_dir = os.path.join(
    os.path.dirname(__file__),
    config.frontend.project_name,
    "dist",
)

# 2. Монтируем статику (CSS, JS, картинки), чтобы браузер мог их загрузить
app.mount(
    "/assets",
    StaticFiles(directory=os.path.join(frontend_dir, "assets")),
    name="assets",
)


@app.get(routes.BOT_WEB_APP_ENDPOINT)
async def home(response: Response):
    print(response.headers)
    return FileResponse(os.path.join(frontend_dir, "index.html"))


async def main():
    config = uvicorn.Config(
        app=app,
        loop="asyncio",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
    server = uvicorn.Server(config=config)

    await server.serve()


try:
    print("ℹ️ Запущен!")
    asyncio.run(main())
except KeyboardInterrupt:
    print("ℹ️ Остановлен!")
