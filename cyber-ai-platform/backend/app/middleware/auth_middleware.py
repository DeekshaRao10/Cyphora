from fastapi import Request
from fastapi.responses import JSONResponse


async def auth_middleware(
    request: Request,
    call_next
):

    # skip login route
    if request.url.path == "/api/login":

        response = await call_next(
            request
        )

        return response

    token = request.headers.get(
        "Authorization"
    )

    if not token:

        return JSONResponse(
            status_code=401,
            content={
                "message":
                "Unauthorized"
            }
        )

    response = await call_next(
        request
    )

    return response