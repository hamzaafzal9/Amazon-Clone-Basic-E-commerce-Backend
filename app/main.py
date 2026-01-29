from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles 
from app.core.database import engine, Base
# Updated imports to include 'review'
from app.models import user, product, order, review 
from app.routers import user as user_router
from app.routers import auth as auth_router
from app.routers import product as product_router
from app.routers import order as order_router
from app.routers import review as review_router # <--- NEW
from app.routers import web as web_router 

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Tables created!")

app = FastAPI(title="Amazon Clone API")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(user_router.router)
app.include_router(auth_router.router)
app.include_router(product_router.router)
app.include_router(order_router.router)
app.include_router(review_router.router) # <--- NEW
app.include_router(web_router.router) 

@app.get("/api-status")
def api_status():
    return {"message": "Server is running!", "status": "active"}