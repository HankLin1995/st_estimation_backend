from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.database import init_db
from app.projects.routers import router as projects_router
from app.coordinates.routers import router as coordinates_router
from app.images.routers import router as images_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_db()
    yield
    # Shutdown (if needed)


app = FastAPI(
    title="水利工程專案估算系統",
    description="Irrigation Engineering Estimation System API",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(projects_router)
app.include_router(coordinates_router)
app.include_router(images_router)


@app.get("/")
def root():
    return {"message": "水利工程專案估算系統 API", "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
