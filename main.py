import uvicorn
from fastapi import FastAPI

app = FastAPI(
    title='FastAPI application',
    description='Fastapi learning app from Stepik',
    version='1.0.0'
)

@app.get("/")
async def read_root():
    return {"message": "Hello Uvicorn!"}

if __name__ == "__main__":
    uvicorn.run("main:app", host='0.0.0.0', port=8000, reload=True) 