from fastapi import FastAPI, HTTPException
import asyncio

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.api_route("/api/data_source_one", methods=["GET", "HEAD"])
async def source_one():
    await asyncio.sleep(1)
    return {"source": "one", "data": [1, 2, 3]}


@app.api_route("/api/data_source_two", methods=["GET", "HEAD"])
async def source_two(fail: bool = False):
    await asyncio.sleep(1)

    if fail:
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )

    return {"source": "two", "data": [4, 5, 6]}