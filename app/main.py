from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.route.registrationRoute import router
from app.route.aiRoute import chat
from app.route.leadroute import lead

from app.database.registration import create_table
from app.database.lead import create_lead_table

app = FastAPI(
    title="AI-Powered Business Automation Assistant",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
         "http://127.0.0.1:5500",
         "http://localhost:5500",
         "https://ai-business-automation-assistants.onrender.com"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(chat)
app.include_router(lead)

create_table()
create_lead_table()