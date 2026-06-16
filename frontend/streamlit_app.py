import streamlit as st
import requests
API_URL = "http://127.0.0.1:8000"

dashboard = requests.get(
    f"{API_URL}/dashboard"
).json()

col1, col2, col3 = st.columns(3)

col1.metric(
    "📦 Orders",
    dashboard["total_orders"]
)

col2.metric(
    "💰 Revenue",
    f"₹{dashboard['revenue']}"
)

col3.metric(
    "🍕 Top Pizza",
    dashboard["top_pizza"]
)

MENU = {
    "Margherita": 250,
    "Pepperoni": 400,
    "Veggie Supreme": 300,
    "Farmhouse": 350,
    "Cheese Burst": 450
}
# ----------------------------
# Page Configuration
# ----------------------------
with st.sidebar:

    st.header("🍕 Pizza Menu")

    for pizza, price in MENU.items():

        st.write(
            f"{pizza} - ₹{price}"
        )
st.set_page_config(
    page_title="Pizza Order AI Assistant",
    page_icon="🍕",
    layout="wide"
)

st.sidebar.title("📜 Previous Orders")

history = requests.post(
    f"{API_URL}/chat",
    json={
        "message":"show history"
    }
)

st.sidebar.text(
    history.json()["response"]
)
# ----------------------------
# Header
# ----------------------------

st.title("🍕 Pizza Order AI Assistant")
st.markdown(
    "Order pizzas using natural language powered by Groq + FastAPI."
)

# ----------------------------
# Session State
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# Display Chat History
# ----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# ----------------------------
# User Input
# ----------------------------

user_input = st.chat_input(
    "Type your pizza order..."
)

# ----------------------------
# Handle Chat
# ----------------------------

if user_input:

    # Display User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.write(user_input)

    try:

        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={
                "message": user_input
            },
            timeout=30
        )

        if response.status_code == 200:

            assistant_response = response.json().get(
                "response",
                "No response received."
            )

        else:

            assistant_response = (
                f"API Error: {response.status_code}"
            )

    except Exception as e:

        assistant_response = (
            f"Connection Error: {str(e)}"
        )

    # Store Assistant Message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response
        }
    )

    # Display Assistant Message
    with st.chat_message("assistant"):
        st.write(assistant_response)

# ----------------------------
# Orders Panel
# ----------------------------

st.divider()

st.subheader("📋 Current Orders")

try:

    orders_response = requests.get(
        "http://127.0.0.1:8000/orders",
        timeout=10
    )

    if orders_response.status_code == 200:

        orders = orders_response.json().get(
            "orders",
            "No orders found."
        )

        st.text(orders)

    else:

        st.error(
            f"Unable to fetch orders. Status Code: {orders_response.status_code}"
        )

except Exception as e:

    st.error(
        f"FastAPI connection error: {str(e)}"
    )

# ----------------------------
# Footer
# ----------------------------

st.divider()

st.caption(
    "Powered by Groq + FastAPI + SQLite + Streamlit"
)