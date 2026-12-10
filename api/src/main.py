from fastapi import FastAPI, Response, status

app = FastAPI(title="Macros App")


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}


@app.get("/health")
def health_check(response: Response):
    response.status_code = status.HTTP_200_OK
    return {"status": "healthy"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
