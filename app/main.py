from fastapi import FastAPI, Request
from . import models
from .database import engine,Base
from .routes import transactions,auth
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler
from app.utils.limiter import limiter 
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI(title='Expense Tracker API')
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(engine)

# limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(429, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)


app.include_router(transactions.router)
app.include_router(auth.router)






