from database.db import create_table
from services.groq_service import (
    parse_user_request
)

from tools.order_tools import (
    execute_action
)
from services import memory_service
from database.db import clear_orders
create_table()
clear_orders()
while True:
    user_input = input("\nYou: ")
    if (
    memory_service.pending_order
    and user_input.lower() in [
        "small",
        "medium",
        "large"
    ]
):

      pending = memory_service.pending_order

      result = execute_action(
        type(
            "TempAction",
            (),
            {
                "action": "add_order",
                "pizza_name": pending["pizza_name"],
                "size": user_input.capitalize(),
                "quantity": pending["quantity"]
            }
        )()
    )

      memory_service.pending_order = None

      print("\nAssistant:")
      print(result)

      continue
    

    if user_input.lower() == "exit":
        break

    action = parse_user_request(
        user_input
    )

    result = execute_action(
        action
    )

    print("\nAssistant:")
    print(result)
