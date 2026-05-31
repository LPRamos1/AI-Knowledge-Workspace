from fastapi import FastAPI

from app.api.routes.document_routes import router as document_router
from app.core.config import settings

app = FastAPI(title=settings.project_name)


app.include_router(document_router)
