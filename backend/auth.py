import os
import httpx

from fastapi import HTTPException, Request
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions


def require_user(request: Request):

    # Check whether the request contains a session
    if not request.cookies.get("__session") and not request.headers.get("authorization"):
        raise HTTPException(401, "Sign in required")

    # Read the Clerk secret key
    key = os.getenv("CLERK_SECRET_KEY")

    if not key:
        raise HTTPException(503, "Authentication unavailable")

    # Get the allowed application origin
    origin = os.getenv("APP_ORIGIN", "http://localhost:8000")

    # Create an HTTP request for Clerk verification
    incoming = httpx.Request(
        request.method,
        str(request.url),
        headers=request.headers.raw
    )

    options = AuthenticateRequestOptions(
        authorized_parties=[origin]
    )

    # Ask Clerk to verify the session
    state = Clerk(bearer_auth=key).authenticate_request(
        incoming, options
    )

    # Reject invalid sessions
    if not state.is_signed_in:
        raise HTTPException(401, "Invalid session")

    # Return the verified user ID
    return state.payload["sub"]