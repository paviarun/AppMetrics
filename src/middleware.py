from fastapi import FastAPI, Request
import time
import logging
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

# Configure logging
logger = logging.getLogger("uvicorn.access")
logger.disabled = True  # Disable default access logs

# Register middleware globally
def register_middleware(app: FastAPI):

    # Custom logging middleware
    @app.middleware("http")
    async def custom_logging(request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        processing_time = time.time() - start_time

        # Log the request details
        message = (
            f"{request.client.host}:{request.client.port} - {request.method} - {request.url.path} - "
            f"Status: {response.status_code} - Completed in {processing_time:.4f}s"
        )
        print(message)
        return response

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Allow all origins (restrict in production)
        allow_methods=["*"],  # Allow all HTTP methods
        allow_headers=["*"],  # Allow all headers
        allow_credentials=True  # Support cookies
    )

    # Add Trusted Host middleware
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["*"]  # Accept all hosts (update for production)
    )
