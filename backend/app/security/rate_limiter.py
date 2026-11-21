import time
from collections import defaultdict, deque
from threading import Lock
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse


class RateLimitMiddleware(BaseHTTPMiddleware):
    """
    In-memory sliding-window rate limiter.
    Protects authentication, chat, and general endpoints from abuse and DoS.
    """

    def __init__(self, app, enabled: bool = True):
        super().__init__(app)
        self.enabled = enabled
        self._history = defaultdict(deque)
        self._lock = Lock()

        # Route-specific rate limits: (max_requests, window_seconds)
        self.limits = {
            "/api/v1/auth/login": (10, 60),
            "/api/v1/auth/register": (10, 60),
            "/api/v1/auth/reset-password": (5, 60),
            "/api/v1/chat": (30, 60),
            "/api/v1/chat/stream": (30, 60),
            "default": (120, 60),
        }

        # Whitelisted paths that are never rate-limited
        self.whitelist = {
            "/api/v1/health",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/",
        }

    def _get_client_id(self, request: Request) -> str:
        # Prefer Authorization token subject if available, otherwise client IP
        auth = request.headers.get("Authorization", "")
        if auth.startswith("Bearer "):
            return auth[7:40]
        forwarded = request.headers.get("X-Forwarded-For")
        if forwarded:
            return forwarded.split(",")[0].strip()
        return request.client.host if request.client else "unknown"

    def _get_limit(self, path: str) -> tuple[int, int]:
        for prefix, limit in self.limits.items():
            if prefix != "default" and path.startswith(prefix):
                return limit
        return self.limits["default"]

    async def dispatch(self, request: Request, call_next):
        if not self.enabled:
            return await call_next(request)

        path = request.url.path

        if path in self.whitelist:
            return await call_next(request)

        client_id = self._get_client_id(request)
        max_requests, window_seconds = self._get_limit(path)
        now = time.time()
        bucket_key = f"{client_id}:{path}"

        with self._lock:
            queue = self._history[bucket_key]
            # Remove requests older than the window
            while queue and queue[0] <= now - window_seconds:
                queue.popleft()

            if len(queue) >= max_requests:
                retry_after = int(window_seconds - (now - queue[0])) + 1
                return JSONResponse(
                    status_code=429,
                    content={
                        "detail": f"Rate limit exceeded. Maximum {max_requests} requests per {window_seconds} seconds allowed.",
                        "retry_after": retry_after,
                    },
                    headers={"Retry-After": str(retry_after)},
                )

            queue.append(now)

        return await call_next(request)

