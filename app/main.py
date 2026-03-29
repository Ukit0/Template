from fastapi import FastAPI
from app.api.routes import views
import uvicorn

app = FastAPI()

app.include_router(views.router)



if __name__ == "__main__":
    uvicorn.run("main:app", reload = True)
