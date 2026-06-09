from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.login import router as login_router

app = FastAPI(
    title="Cyphora AI Backend"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include login API
app.include_router(login_router)


@app.get("/")
def home():
    return {
        "message": "Cyphora Backend Running"
    }