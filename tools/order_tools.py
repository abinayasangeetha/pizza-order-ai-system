from services.order_service import (
    add_to_cart,
    remove_from_cart,
    show_cart,
    checkout,
    show_order_history,
    clear_cart,
    update_cart_item
)
from services import memory_service

def execute_action(action_data):

    action = action_data.action

    if action is None:
        return "Could not understand request"

    # ADD ORDER

    if action == "add_order":

        if not action_data.items:
            return "No pizza items found"

        responses = []

        for item in action_data.items:

            if item.size is None:

                memory_service.pending_order = {
                 "pizza_name": item.pizza_name,
                 "quantity": item.quantity
                }

                return (
                f"Please specify size for "
                f"{item.pizza_name}"
                )

            if item.quantity is None:
                return (
                    f"Please specify quantity for "
                    f"{item.pizza_name}"
                )

            responses.append(
                add_to_cart(
                    item.pizza_name,
                    item.size,
                    item.quantity
                )
            )

        return "\n".join(responses)
    
    elif action == "update_order":

        if not action_data.items:
            return "Which pizza would you like to update?"

        item = action_data.items[0]

        return update_cart_item(
        pizza_name=item.pizza_name,
        quantity=item.quantity,
        size=item.size
    )
    # REMOVE

    elif action == "remove_order":

        if not action_data.items:
            return "Which pizza should I remove?"

        return remove_from_cart(
            action_data.items[0].pizza_name
        )

    # VIEW

    elif action == "view_order":

        return show_cart()

    # CHECKOUT

    elif action == "checkout":

        return checkout()

    # HISTORY

    elif action == "show_history":
 
        return show_order_history()

    elif action == "new_order":

        return clear_cart()
    elif action == "menu":

        from services.memory_service import MENU

        menu_text = []

        for pizza, price in MENU.items():
           menu_text.append(
            f"{pizza} - ₹{price}"
        )

        return "\n".join(menu_text)

    return "Unknown action"