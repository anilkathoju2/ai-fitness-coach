from fastapi import FastAPI
from app.database import Base, engine
from app.routes import ai_routes

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(ai_routes.router)

@app.get('/')
def home():
    return {
        'message': 'AI Fitness Coach API Running'
    }