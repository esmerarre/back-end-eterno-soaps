from fastapi import FastAPI
from app.routes.product_routes import router as product_router
from app.routes.category_routes import router as category_router
from app.routes.variant_routes import router as variant_router
from app.routes.contact import router as contact_router
from fastapi.middleware.cors import CORSMiddleware
from app.routes.checkout_routes import router as checkout_router
from app.routes.admin_routes import router as admin_router
from app.routes.upload_routes import router as upload_router
from app.routes.image_routes import router as image_router
from app.routes.stripe_webhooks import router as stripe_webhook_router
from app.routes.order_admin_routes import router as order_admin_router

app = FastAPI()

origins = [
    "http://localhost:5173",   # Vite frontend
    "http://127.0.0.1:5173",
    "https://front-end-eterno-soaps.onrender.com",
    "https://eternosoaps.com",
    "https://www.eternosoaps.com",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # allow POST, GET, OPTIONS, etc.
    allow_headers=["*"],
)

app.include_router(product_router)
app.include_router(category_router)
app.include_router(variant_router)
app.include_router(contact_router)
app.include_router(checkout_router)
app.include_router(admin_router)
app.include_router(upload_router)
app.include_router(image_router)
app.include_router(stripe_webhook_router)
app.include_router(order_admin_router)