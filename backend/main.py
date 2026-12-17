from fastapi import FastAPI

app = FastAPI(title="Closer API")


@app.get("/api")
def welcome() -> dict[str, str]:
    return {"message": "Welcome to the Closer API."}
