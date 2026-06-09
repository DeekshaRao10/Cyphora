from fastapi import Request
import time


async def logging_middleware(
    request: Request,
    call_next
):

    start_time = time.time()

    user_ip = (
        request.client.host
    )

    print(
        f"IP: {user_ip}"
    )

    print(
        f"Method: {request.method}"
    )

    print(
        f"Path: {request.url.path}"
    )

    response = await call_next(
        request
    )

    process_time = (
        time.time()
        - start_time
    )

    print(
        f"Completed in "
        f"{process_time:.2f}s"
    )

    return response