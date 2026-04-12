from fastapi import FastAPI
from routes.users import router as user_router

# Fast API APP entrypoint
app = FastAPI()
# include the user router
app.include_router(user_router)
