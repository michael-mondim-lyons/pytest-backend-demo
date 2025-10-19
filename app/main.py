from fastapi import FastAPI
from app.routes import router  # Import the router from routes.py

app = FastAPI()  # Create the FastAPI app instance
app.include_router(router)  # Attach the router to the app
