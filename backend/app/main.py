from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from contextlib import asynccontextmanager
import logging
from app.routes import auth, user, chat, models, memory, workflows, rag
from app.config import settings
from app.tools.mcp_client import MCPServerManager

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize MCP servers on startup
    try:
        # Example: Connect to a standard MCP memory server via npx
        mcp_manager = MCPServerManager("npx", ["-y", "@modelcontextprotocol/server-memory"])
        # In a real setup, you would loop through a configuration of MCP servers here
        tools_registered = await mcp_manager._fetch_and_register_tools_async()
        logger.info(f"Initialized MCP with tools: {tools_registered}")
    except Exception as e:
        logger.error(f"Failed to initialize MCP: {e}")
    yield

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="Zynthra AI API", lifespan=lifespan)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

origins = [settings.FRONTEND_URL]
if settings.ENVIRONMENT == "development":
    origins.append("http://localhost:3000")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(chat.router)
app.include_router(models.router)
app.include_router(memory.router)
app.include_router(workflows.router)
app.include_router(rag.router)

@app.get("/")
@limiter.limit("5/minute")
def home(request: Request):
    return {"message": "Zynthra AI Backend Running"}
