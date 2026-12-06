from fastapi import FastAPI

app = FastAPI(title="Python CI/CD Demo")


@app.get("/")
def root():
    return {"message": "Hello from Docker + GitHub Actions!"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}
