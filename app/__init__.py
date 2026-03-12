from fastapi import FastAPI
from app.routes.session import router
from app.db import test_connection

app = FastAPI(title = 'Adaptive Diagnostic Engine')

# when server start - > test database connection 
@app.on_event("startup")
async def startup():
    await test_connection()

# include all routes from session.py
app.include_router(router)

