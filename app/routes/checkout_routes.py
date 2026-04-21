from fastapi import APIRouter
from pydantic import BaseModel
import stripe
import os
from dotenv import load_dotenv
load_dotenv()

# Stripe secret key (use environment variable)
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

FRONTEND_URL = os.getenv("FRONTEND_URL")

router = APIRouter(tags=["Checkout"], prefix="/api")

# Pydantic model for items
class CartItem(BaseModel):
    id: int
    name: str
    price: float
    quantity: int

class CheckoutRequest(BaseModel):
    items: list[CartItem]

# Checkout session route
@router.post("/checkout")
def create_checkout_session(data: CheckoutRequest):
    try:
        session = stripe.checkout.Session.create(
            mode="payment",
            payment_method_types=["card"],
            line_items=[
                {
                    "price_data": {
                        "currency": "usd",
                        "product_data": {"name": item.name},
                        "unit_amount": int(item.price * 100),
                    },
                    "quantity": item.quantity,
                }
                for item in data.items
            ],
        shipping_address_collection={
            "allowed_countries": ["US"],
            },
        shipping_options=[
            {
                "shipping_rate": "shr_1TOkaALKsJCtJjiLcl80guKw",
            },
            {
                "shipping_rate": "shr_1TOkZRLKsJCtJjiLT2aTr9Tl",
            },
        ],
            success_url=f"{FRONTEND_URL}/success",
            cancel_url=f"{FRONTEND_URL}/cancel",
        )
        print("Stripe checkout session created successfully")
        return {"url": session.url}
    except Exception as e:
        return {"error": str(e)}
