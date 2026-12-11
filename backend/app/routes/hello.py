from fastapi import APIRouter, Request
from pydantic import BaseModel

from ..security.rate_limit import limiter

router = APIRouter()


class HelloResponse(BaseModel):
    message: str


@router.get("/api/hello", response_model=HelloResponse)
@limiter.limit("60/minute")
def hello(request: Request) -> HelloResponse:
    return HelloResponse(message="Hello, World!")
