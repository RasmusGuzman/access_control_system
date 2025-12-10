from fastapi import Request, Response
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import JSONResponse
from typing import Callable

from logger.get_logger import logger


async def exception_middleware(
    request: Request,
    call_next: Callable[[Request], Response]
) -> Response:
    try:
        response = await call_next(request)
        return response
    except RequestValidationError as e:
        logger.warning(f"Validation error on {request.url}: {e}")
        return JSONResponse(
            status_code=422,
            content={"detail": "Validation error", "errors": e.errors()}
        )
    except StarletteHTTPException as e:

        return JSONResponse(
            status_code=e.status_code,
            content={"detail": e.detail}
        )
    except Exception as e:
        logger.error(f"Unexpected error on {request.url}: {type(e).__name__}: {e}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={
                "detail": "Internal server error",
                "debug_info": str(e)
            }
        )
