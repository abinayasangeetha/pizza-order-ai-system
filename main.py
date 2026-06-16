from fastapi import FastAPI
from pydantic import BaseModel

from database.db import create_tables
from services.groq_service import parse_user_request
from tools.order_tools import execute_action
from services.order_service import (
    show_cart,
    get_dashboard_metrics
)
from services import memory_service
from services.order_service import update_cart_item
app = FastAPI()

create_tables()


class ChatRequest(BaseModel):
    message: str
@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message.strip()

    # COMPLETE PENDING ORDER

    if (
        memory_service.pending_order
        and user_message.lower()
        in ["small", "medium", "large"]
    ):

        pending = memory_service.pending_order

        result = execute_action(
            type(
                "TempAction",
                (),
                {
                    "action": "add_order",
                    "items": [
                        type(
                            "TempItem",
                            (),
                            {
                                "pizza_name": pending["pizza_name"],
                                "size": user_message.capitalize(),
                                "quantity": pending["quantity"]
                            }
                        )()
                    ]
                }
            )()
        )

        memory_service.pending_order = None

        return {
            "response": result
        }
    
    if (
    memory_service.last_modified_item
    and user_message.lower().startswith("make it")
):

        words = user_message.split()

        number = None

        for word in words:
            if word.isdigit():
              number = int(word)
              break

        if number:

            result = update_cart_item(
             pizza_name=memory_service.last_modified_item["pizza_name"],
             quantity=number
        )

            return {
            "response": result
        }
    sizes = ["small", "medium", "large"]

    if (
    memory_service.last_modified_item
    and user_message.lower().startswith(
        ("change it", "make it")
    )
):

      for size in sizes:

        if size in user_message.lower():

            result = update_cart_item(
                pizza_name=
                memory_service.last_modified_item[
                    "pizza_name"
                ],
                size=size.capitalize()
            )

            return {
                "response": result
            }
        
    action = parse_user_request(
        user_message
    )

    result = execute_action(
        action
    )

    return {
        "response": result
    }
@app.get("/orders")
def get_orders():

    return {
        "orders": show_cart()
    }
@app.get("/dashboard")
def dashboard():

    return get_dashboard_metrics()