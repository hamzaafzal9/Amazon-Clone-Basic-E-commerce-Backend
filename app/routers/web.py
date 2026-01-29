from fastapi import HTTPException # <--- Add this to imports at the top if missing
from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import Optional 
from app.core import database
from app.models import product as product_model
from app.core import deps

# Setup the template engine
templates = Jinja2Templates(directory="app/templates")

router = APIRouter(include_in_schema=False)

# 1. Home Page (With Search Logic)
@router.get("/", response_class=HTMLResponse)
def home(
    request: Request, 
    search: Optional[str] = None, 
    category: Optional[str] = None, # <--- NEW PARAMETER
    db: Session = Depends(database.get_db)
):
    query = db.query(product_model.Product)
    
    # 1. Search Logic
    if search:
        query = query.filter(product_model.Product.name.ilike(f"%{search}%"))
    
    # 2. Category Filter Logic (NEW)
    if category:
        query = query.filter(product_model.Product.category == category)
    
    products = query.all()
    
    return templates.TemplateResponse("home.html", {
        "request": request, 
        "products": products,
        "search_query": search,
        "selected_category": category # Pass this to HTML to highlight the active link
    })

# 2. Login Page
@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

# 3. Register Page
@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

# 4. Create Product Page
@router.get("/create-product", response_class=HTMLResponse)
def create_product_page(request: Request):
    return templates.TemplateResponse("create_product.html", {"request": request})

# 5. Cart Page
@router.get("/cart", response_class=HTMLResponse)
def cart_page(request: Request):
    return templates.TemplateResponse("cart.html", {"request": request})

# 6. Profile Page
@router.get("/profile", response_class=HTMLResponse)
def profile_page(request: Request):
    return templates.TemplateResponse("profile.html", {"request": request})

# 7. Orders Page
@router.get("/orders", response_class=HTMLResponse)
def orders_page(request: Request):
    return templates.TemplateResponse("orders.html", {"request": request})

# 8. Product Detail Page
@router.get("/product/{id}", response_class=HTMLResponse)
def product_detail(request: Request, id: int, db: Session = Depends(database.get_db)):
    product = db.query(product_model.Product).filter(product_model.Product.id == id).first()
    
    if not product:
        return templates.TemplateResponse("home.html", {"request": request, "products": []}) # Or a 404 page
        
    return templates.TemplateResponse("product_detail.html", {
        "request": request, 
        "product": product
    })

# 9. Seller Dashboard Page
@router.get("/seller-dashboard", response_class=HTMLResponse)
def seller_dashboard(request: Request):
    return templates.TemplateResponse("seller_dashboard.html", {"request": request})

