# Import standard libraries
from fastapi import FastAPI
from sqlmodel import SQLModel
from fastapi.middleware.cors import CORSMiddleware

# Import local modules
from src.postgres import engine

# Import modules
from .postgres import engine
from datetime import datetime

# Import routers
from src.auth.router import router as auth_router
from src.find_bus.router import router as find_bus_router
from src.updateaccount.router import router as updateaccount_router
from src.tickethistory.router import router as ticket_history_router
from src.ticket.router import router as ticket_router
from src.lookup_ticket.router import router as lookup_ticket_router
from src.cas_account.router import router as casaccount_router
from src.posgres_history.router import router as postgrehistory_router
app = FastAPI()

app = FastAPI()

# This could be moved to a configuration file or environment variable
origins = [
    "http://localhost",
    "http://localhost:8080",
    "http://localhost:3000",
    "http://127.0.0.1:8001"
    "http://127.0.0.1:8000"

]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_request_time(request, call_next):
    start_time = datetime.now()

    response = await call_next(request)

    end_time = datetime.now()
    duration = end_time - start_time

    print(f"Path: {request.url.path}, Duration: {duration}")

    return response



@app.on_event("startup")
async def create_tables():
    SQLModel.metadata.create_all(engine)


@app.get("/status")
def get_status():
    return {"Status": "OK"}


app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(find_bus_router, prefix="/find_bus", tags=["find_bus"])
app.include_router(
    updateaccount_router, prefix="/updateaccount", tags=["updateaccount"]
)
app.include_router(ticket_history_router, prefix="/history", tags=["history"])
app.include_router(ticket_router, prefix="/ticket", tags=["ticket"])
app.include_router(
    lookup_ticket_router, prefix="/lookup_ticket", tags=["lookup_ticket"]
)

app.include_router(casaccount_router, prefix="/casaccount", tags=["cas_account"])
app.include_router(postgrehistory_router, prefix="/search_tickets", tags=["postgrehistory_router"])