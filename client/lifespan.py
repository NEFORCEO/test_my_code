from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from db.session import init_db

@asynccontextmanager
async def start_app(app: FastAPI):
    await init_db()
    logging.info("Start app")
    yield
    logging.info("App close")
    