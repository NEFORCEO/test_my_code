from fastapi import FastAPI
from routers.router import router
from client.lifespan import start_app
from schemas.schemas import AppSchema

app = FastAPI(lifespan=start_app)



@app.get('/', tags=["Инфрмация о приложении"], response_model=AppSchema)
def index():
    return {
        "status_code": 200,
        "developer": "@NEFORNDU",
        "ping": "pong"
    }

app.include_router(router=router)


