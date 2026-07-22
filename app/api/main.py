from fastapi import FastAPI

from app.api.customer import router as customer_router
from app.api.manager import router as manager_router

app = FastAPI(
    title="Customer Support AI",
    version="2.0"
)

app.include_router(customer_router)
app.include_router(manager_router)


@app.get("/")
def home():
    return {"status": "running"}