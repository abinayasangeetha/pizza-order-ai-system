from database.db import get_connection
from services.memory_service import MENU
from datetime import datetime
from services import memory_service

def add_to_cart(
    pizza_name,
    size,
    quantity
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, quantity
        FROM cart_items
        WHERE pizza_name=? AND size=?
        """,
        (pizza_name, size)
    )

    existing = cursor.fetchone()

    if existing:

        item_id, current_qty = existing

        cursor.execute(
            """
            UPDATE cart_items
            SET quantity=?
            WHERE id=?
            """,
            (
                current_qty + quantity,
                item_id
            )
        )

    else:

        cursor.execute(
            """
            INSERT INTO cart_items
            (pizza_name,size,quantity)
            VALUES (?,?,?)
            """,
            (
                pizza_name,
                size,
                quantity
            )
        )

    conn.commit()
    conn.close()
    memory_service.last_modified_item = {
    "pizza_name": pizza_name
    }
    return f"Added {quantity} {size} {pizza_name}"
def show_cart():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT pizza_name,
               size,
               quantity
        FROM cart_items
    """)

    items = cursor.fetchall()

    conn.close()

    if not items:
        return "Cart is empty"

    summary = []

    total = 0

    for pizza, size, qty in items:

        subtotal = MENU[pizza] * qty

        total += subtotal

        summary.append(
            f"{qty} x {size} {pizza} - ₹{subtotal}"
        )

    summary.append("")
    summary.append(
        f"Total Amount: ₹{total}"
    )

    return "\n".join(summary)
def remove_from_cart(
    pizza_name
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM cart_items
        WHERE pizza_name=?
        """,
        (pizza_name,)
    )

    conn.commit()
    conn.close()

    return f"{pizza_name} removed from cart"
def checkout():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT pizza_name,
               size,
               quantity
        FROM cart_items
    """)

    items = cursor.fetchall()

    if not items:
        conn.close()
        return "Cart is empty"

    summary = []
    total = 0

    for pizza, size, qty in items:

        subtotal = MENU[pizza] * qty

        total += subtotal

        summary.append(
            f"{qty} x {size} {pizza}"
        )

    final_summary = "\n".join(summary)

    cursor.execute(
        """
        INSERT INTO order_history
        (
            summary,
            total_amount,
            created_at
        )
        VALUES (?,?,?)
        """,
        (
            final_summary,
            total,
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )
    
    order_id = cursor.lastrowid
    cursor.execute(
        "DELETE FROM cart_items"
    )

    conn.commit()
    conn.close()

    return (
    f"Order Confirmed ✅\n\n"
    f"Order ID: {order_id}\n\n"
    f"{final_summary}\n\n"
    f"Total Amount: ₹{total}"
)
def show_order_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT order_id,
               total_amount,
               created_at
        FROM order_history
        ORDER BY order_id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    if not rows:
        return "No previous orders"

    result = []

    for order_id, total, created_at in rows:

        result.append(
            f"Order #{order_id} | ₹{total} | {created_at}"
        )

    return "\n".join(result)
def clear_cart():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM cart_items"
    )

    conn.commit()
    conn.close()

    return "Cart cleared. You can start a new order."

def update_cart_item(
    pizza_name,
    quantity=None,
    size=None
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id,
               quantity,
               size
        FROM cart_items
        WHERE pizza_name=?
        """,
        (pizza_name,)
    )

    item = cursor.fetchone()

    if not item:

        conn.close()

        return f"{pizza_name} not found in cart"

    item_id, old_qty, old_size = item

    new_qty = (
        quantity
        if quantity is not None
        else old_qty
    )

    new_size = (
        size
        if size is not None
        else old_size
    )

    cursor.execute(
        """
        UPDATE cart_items
        SET quantity=?,
            size=?
        WHERE id=?
        """,
        (
            new_qty,
            new_size,
            item_id
        )
    )

    conn.commit()
    conn.close()
    memory_service.last_modified_item = {
    "pizza_name": pizza_name
}
    return (
        f"{pizza_name} updated successfully"
    )
def get_dashboard_metrics():

    conn = get_connection()
    cursor = conn.cursor()

    # Total Orders
    cursor.execute("""
        SELECT COUNT(*)
        FROM order_history
    """)
    total_orders = cursor.fetchone()[0]

    # Total Revenue
    cursor.execute("""
        SELECT COALESCE(SUM(total_amount),0)
        FROM order_history
    """)
    revenue = cursor.fetchone()[0]

    # Most Ordered Pizza
    cursor.execute("""
        SELECT summary
        FROM order_history
    """)

    rows = cursor.fetchall()

    pizza_count = {}

    for row in rows:

        summary = row[0]

        lines = summary.split("\n")

        for line in lines:

            words = line.split()

            if len(words) >= 4:

                pizza = " ".join(words[2:])

                pizza_count[pizza] = pizza_count.get(
                    pizza,
                    0
                ) + 1

    if pizza_count:

        top_pizza = max(
            pizza_count,
            key=pizza_count.get
        )

    else:

        top_pizza = "None"

    conn.close()

    return {
        "total_orders": total_orders,
        "revenue": revenue,
        "top_pizza": top_pizza
    }