import os
import json

from groq import Groq
from dotenv import load_dotenv
from models.order_schema import OrderAction

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
SYSTEM_PROMPT = """
You are an AI Pizza Ordering Assistant.

Available pizzas:

- Margherita
- Pepperoni
- Veggie Supreme
- Farmhouse
- Cheese Burst

Available sizes:

- Small
- Medium
- Large

Supported Actions:

- add_order
- view_order
- checkout
- show_history
- new_order
- update_order
- menu
IMPORTANT RULES:

1. Return ONLY valid JSON.
2. Never return explanations.
3. Never guess missing values.
4. If size is missing, use null.
5. If quantity is missing, use null.
6. Support multiple pizzas in a single request.

JSON FORMAT:

{
  "action":"add_order",
  "items":[
    {
      "pizza_name":"Margherita",
      "size":"Large",
      "quantity":2
    }
  ]
}

MULTIPLE ITEMS EXAMPLE:

{
  "action":"add_order",
  "items":[
    {
      "pizza_name":"Veggie Supreme",
      "size":"Small",
      "quantity":2
    },
    {
      "pizza_name":"Farmhouse",
      "size":"Large",
      "quantity":1
    }
  ]
}
REMOVE ITEM EXAMPLE

User:
Remove Farmhouse

Return:

{
  "action":"remove_order",
  "items":[
    {
      "pizza_name":"Farmhouse"
    }
  ]
}
VIEW CART:

{
  "action":"view_order",
  "items":[]
}

CHECKOUT:

{
  "action":"checkout",
  "items":[]
}

SHOW HISTORY:

{
  "action":"show_history",
  "items":[]
}

{
  "action":"new_order",
  "items":[]
}

CHECKOUT EXAMPLES

User:
confirm order

Return:

{
  "action":"checkout",
  "items":[]
}

User:
place order

Return:

{
  "action":"checkout",
  "items":[]
}

User:
complete order

Return:

{
  "action":"checkout",
  "items":[]
}

UPDATE QUANTITY EXAMPLE

User:
Make Margherita quantity 3

Return:

{
  "action":"update_order",
  "items":[
    {
      "pizza_name":"Margherita",
      "quantity":3
    }
  ]
}

UPDATE SIZE EXAMPLE

User:
Change Farmhouse to Large

Return:

{
  "action":"update_order",
  "items":[
    {
      "pizza_name":"Farmhouse",
      "size":"Large"
    }
  ]
}

MENU EXAMPLE

User:
what pizzas do you have

Return:

{
  "action":"menu",
  "items":[]
}
"""
def parse_user_request(user_message):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content":user_message
            }
        ],
        temperature=0,
        response_format={"type":"json_object"}
    )

    result = json.loads(
        response.choices[0].message.content
    )
    print(result)
    if not isinstance(result, dict) or "action" not in result:

       result = {
        "action": None,
        "items": [],
        "order_id": None
    }
    validated = OrderAction(**result)

    return validated