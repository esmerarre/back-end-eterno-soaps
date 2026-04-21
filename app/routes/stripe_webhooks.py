from fastapi import APIRouter, Request, HTTPException, Depends
import os
import stripe
from app.db import get_db
from sqlalchemy.orm import Session
from app.models.order import Order
from app.models.order_details import OrderDetails

router = APIRouter(prefix="/webhooks", tags=["stripe"])

stripe.api_key = os.getenv("STRIPE_API_KEY") or os.getenv("STRIPE_SECRET_KEY")
WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")


@router.post("/stripe")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")
    if not WEBHOOK_SECRET:
        raise HTTPException(status_code=500, detail="STRIPE_WEBHOOK_SECRET not configured")

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, WEBHOOK_SECRET)
    except ValueError:
        # Invalid payload
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")

    # Handle the checkout.session.completed event
    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        # Retrieve full session with line items
        try:
            session = stripe.checkout.Session.retrieve(session["id"], expand=["line_items.data.price.product"])
        except Exception:
            raise HTTPException(status_code=500, detail="Failed to retrieve session from Stripe")

        # Extract basic fields
        customer_name = session.get("customer_details", {}).get("name")
        customer_email = session.get("customer_details", {}).get("email")
        amount_total = session.get("amount_total")
        currency = session.get("currency")
        stripe_session_id = session.get("id")

        # Create Order record
        new_order = Order(
            customer_name=customer_name,
            customer_email=customer_email,
            stripe_session_id=stripe_session_id,
            amount=(amount_total / 100) if amount_total is not None else 0.0,
            currency=currency,
            shipping_address=None,
        )
        db.add(new_order)
        db.commit()
        db.refresh(new_order)

        # Persist each line item as OrderDetails
        line_items = session.get("line_items", {}).get("data", [])
        for item in line_items:
            qty = item.get("quantity", 1)
            price_obj = item.get("price") or {}
            unit_amount = price_obj.get("unit_amount") or 0
            stripe_price_id = price_obj.get("id")
            product = price_obj.get("product")
            product_name = None
            if isinstance(product, dict):
                product_name = product.get("name")

            od = OrderDetails(
                order_id=new_order.id,
                product_variant_id=None,
                product_name=product_name,
                stripe_price_id=stripe_price_id,
                price=(unit_amount / 100) if unit_amount is not None else 0.0,
                quantity=qty,
                total_price=((unit_amount or 0) * qty) / 100,
            )
            db.add(od)
        db.commit()

    return {"status": "ok"}
