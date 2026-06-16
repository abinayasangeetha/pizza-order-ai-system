# 🍕 Pizza Order AI System

An AI-powered Pizza Ordering Assistant built using **Groq LLM**, **FastAPI**, **Streamlit**, and **SQLite**. The assistant understands natural language, extracts structured JSON from user requests, executes backend functions, maintains conversational order memory, and confirms the final order.

---

# 🚀 Features

- 🤖 AI-powered pizza ordering using Groq LLM
- 📦 Structured JSON output for reliable parsing
- ⚙️ Function routing for backend operations
- 🧠 Basic conversational order memory
- 🍕 Supports multiple pizzas in a single order
- ✏️ Update pizza quantity and size
- ❌ Remove items from cart
- 📋 View current cart
- ✅ Checkout and order confirmation
- 📜 Order history
- 📊 Dashboard metrics
- 🌐 FastAPI REST API
- 🎨 Interactive Streamlit frontend

---

# 🏗️ System Architecture

```text
                  +---------------------+
                  |   Streamlit UI      |
                  +----------+----------+
                             |
                             |
                             v
                  +---------------------+
                  |     FastAPI API     |
                  +----------+----------+
                             |
                             |
                             v
                  +---------------------+
                  |     Groq LLM        |
                  | Structured JSON     |
                  +----------+----------+
                             |
                             |
                             v
                  +---------------------+
                  |  Function Router    |
                  +----------+----------+
                             |
            +----------------+----------------+
            |                |                |
            v                v                v
     Add Order       Update Order      Checkout
            |                |                |
            +----------------+----------------+
                             |
                             v
                  +---------------------+
                  |     SQLite DB       |
                  +---------------------+
```

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Groq API | LLM |
| Llama 3.3 70B Versatile | AI Model |
| FastAPI | Backend API |
| Streamlit | Frontend UI |
| SQLite | Database |
| Pydantic | Schema Validation |
| Requests | API Communication |
| Python Dotenv | Environment Variables |

---

# 📂 Project Structure

```text
pizza-order-ai/
│
├── frontend/
│   └── streamlit_app.py
│
├── services/
│   ├── groq_service.py
│   ├── order_service.py
│   └── memory_service.py
│
├── database/
│   ├── db.py
│   └── pizza.db
│
├── models/
│   └── order_schema.py
│
├── tools/
│   └── order_tools.py
│
├── main.py
├── requirements.txt
├── .env
└── README.md
```

---

# ✨ AI Capabilities

## ✅ Structured JSON Output

The Groq model returns structured JSON instead of free-text responses.

Example:

```json
{
    "action": "add_order",
    "items": [
        {
            "pizza_name": "Margherita",
            "size": "Large",
            "quantity": 2
        }
    ]
}
```

The JSON is validated using **Pydantic** before executing backend functions.

---

## ⚙️ Function Routing

Based on the AI-generated JSON, the application routes requests to backend functions such as:

- add_to_cart()
- update_cart_item()
- remove_from_cart()
- show_cart()
- checkout()
- show_order_history()

---

## 🧠 Basic Order Memory

The assistant remembers missing information during conversations.

Example:

```text
User:
Add 2 Margherita

Assistant:
Please specify size.

User:
Large

Assistant:
Added 2 Large Margherita
```

It also remembers the most recently modified order.

Example:

```text
User:
Add 2 Large Margherita

User:
Make it 1

Assistant:
Margherita updated successfully

User:
Change it to Small

Assistant:
Margherita updated successfully
```

---

# 🍕 Supported Operations

- Add Pizza
- Update Quantity
- Update Size
- Remove Pizza
- Show Cart
- Checkout
- Order History
- Start New Order
- Display Pizza Menu

---

# 📊 Dashboard

The Streamlit dashboard includes:

- Total Orders
- Total Revenue
- Most Ordered Pizza
- Current Cart
- Previous Orders
- Structured JSON Output Viewer

---

# 🚀 Installation

Clone the repository.

```bash
git clone https://github.com/YOUR_USERNAME/pizza-order-ai-system.git
```

Move into the project.

```bash
cd pizza-order-ai-system
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the environment.

Windows

```bash
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

# ▶️ Run FastAPI

```bash
uvicorn main:app --reload
```

---

# ▶️ Run Streamlit

```bash
streamlit run frontend/streamlit_app.py
```

---

# 💬 Example Queries

```text
Add 2 Large Margherita
```

```text
Add one Farmhouse and two Pepperoni
```

```text
Show my order
```

```text
Make Margherita quantity 3
```

```text
Change it to Small
```

```text
Remove Pepperoni
```

```text
Confirm Order
```

```text
Show History
```

---

# 📸 Screenshots

<img width="1902" height="882" alt="image" src="https://github.com/user-attachments/assets/d1233103-d70b-4458-8a96-ac22132bdd04" />


<img width="1910" height="687" alt="image" src="https://github.com/user-attachments/assets/2edc4e87-924d-44c4-a51a-06119a3dc5ea" />


<img width="1673" height="648" alt="image" src="https://github.com/user-attachments/assets/c5d8cff1-3452-4e77-9131-25c8a90f333b" />




---

# 🔮 Future Improvements

- Native Groq Function Calling
- Authentication
- User Profiles
- Payment Integration
- Docker Deployment
- Cloud Deployment
- Recommendation Engine
- Voice Ordering
- Multi-language Support

---
