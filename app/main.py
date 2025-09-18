from fastapi import FastAPI

from routers import tasks


app = FastAPI(
    title="To-DO List",
    description="REST API app for managing to-do list."
)

app.include_router(tasks.router)


@app.get("/")
def read_root():
    # Root route just returns a message
    return {"message": "Hello, FastAPI!"}
