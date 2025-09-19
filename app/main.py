import os
import time
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from prometheus_client import CollectorRegistry, Counter, generate_latest, CONTENT_TYPE_LATEST

APP_NAME = os.getenv("APP_NAME", "api")
APP_PORT = int(os.getenv("APP_PORT", "5000"))

app = FastAPI(title=f"DemoApp-{APP_NAME}")

# Dinamik reload edildiğinde metriklerin iki kez register edilmesini
# önlemek için her instance'a özel bir registry kullanıyoruz.
registry = CollectorRegistry()

# HTTP istek counter'ı (PromQL'de http_request_count adıyla geçecek)
HTTP_REQUEST_COUNT = Counter(
    "http_request_count",
    "Total HTTP requests",
    ["app", "path"],
    registry=registry,
)

@app.middleware("http")
async def count_requests(request: Request, call_next):
    response = await call_next(request)
    path = request.url.path
    # Yalnızca başarılı istekleri saymak istersen burada status_code kontrol edebilirsin
    HTTP_REQUEST_COUNT.labels(app=APP_NAME, path=path).inc()
    return response

@app.get("/")
async def root():
    return {"app": APP_NAME, "ts": int(time.time())}

@app.get("/ping")
async def ping():
    return {"pong": True, "app": APP_NAME}

@app.get("/metrics")
async def metrics():
    return PlainTextResponse(
        generate_latest(registry),
        media_type=CONTENT_TYPE_LATEST,
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=APP_PORT, reload=False)
