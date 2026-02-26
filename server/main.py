from fastapi import FastAPI

app=FastAPI(title="Ragpdfchatbot")

@app.get("/test")
async def test():
    return {"message": "Hello World"}