"""
FastAPI Main Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from config.settings import settings
from utils.logger import get_logger

# Import route modules
from api.routes.chat import router as chat_router
from api.routes.memory import router as memory_router
from api.routes.skills import router as skills_router
from api.routes.tools import router as tools_router
from api.routes.permissions import router as permissions_router

logger = get_logger("aria.api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown."""
    logger.info("API starting up...")
    # Initialize MCP server
    try:
        from mcp.server import get_mcp_server
        mcp = get_mcp_server()
        logger.info(f"MCP Server initialized with {len(mcp.list_tools())} tools")
    except Exception as e:
        logger.warning(f"MCP Server initialization: {e}")
    
    yield
    logger.info("API shutting down...")


# Create FastAPI app
app = FastAPI(
    title="ARIA API",
    description="Adaptive Reasoning Intelligence Assistant API",
    version="0.2.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include route modules
app.include_router(chat_router)
app.include_router(memory_router)
app.include_router(skills_router)
app.include_router(tools_router)
app.include_router(permissions_router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "status": "ARIA API is running",
        "version": "0.2.0",
        "endpoints": [
            "/api/chat/message",
            "/api/chat/ws",
            "/api/memory/all",
            "/api/memory/{type}",
            "/api/skills/list",
            "/api/tools/list",
            "/api/permissions/list",
        ],
    }


@app.get("/health")
async def health():
    """Health check."""
    return {
        "status": "healthy",
        "uptime": "checking",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_level=settings.log_level.lower(),
    )
