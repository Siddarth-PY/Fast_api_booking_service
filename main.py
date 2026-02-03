from fastapi import FastAPI
from api.bookings import router as bookings_router

app = FastAPI(title="Bookings Service")

app.include_router(bookings_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
