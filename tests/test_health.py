from fastapi import FastAPI

app = FastAPI(title="Doc Summariser")


@app.get("/health")
def health():
    return {"status": "ok"}
