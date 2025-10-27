from fastapi import FastAPI

from app.api.routes.imovel import router as imovel_router
from app.api.routes.usuarios import router as usuarios_router


def create_application() -> FastAPI:
    app = FastAPI(title="API CAESB Fake")
    app.include_router(imovel_router)
    app.include_router(usuarios_router)
    return app


app = create_application()
