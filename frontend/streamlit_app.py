import streamlit as st
import requests

API_BASE = "http://localhost:8000"

# ─── Page Config ─────────────────────────────────────────────────
st.set_page_config(
    page_title="Restaurant Menu Assistant",
    page_icon="🍽️",
    layout="wide"
)

# ─── Custom Styling ───────────────────────────────────────────────
st.markdown("""
    <style>
        .main { background-color: #faf7f2; }
        .stChatMessage { background-color: #fff8f0; border-radius: 10px; }
        h1 { color: #2c1810; }
        h2, h3 { color: #6b4226; }
        .menu-card {
            background: white;
            padding: 15px;
            border-radius: 10px;
            border-left: 4px solid #c4956a;
            margin-bottom: 10px;
        }
        .tag {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 10px;
            font-size: 12px;
            margin: 2px;
        }
    </style>
""", unsafe_allow_html=True)


# ─── Initialize Session State ─────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []


# ─── Helper Functions ─────────────────────────────────────────────
def send_message(user_message: str):
    try:
        response = requests.post(
            f"{API_BASE}/chat/",
            json={
                "message": user_message,
                "conversation_history": st.session_state.conversation_history
            }
        )
        if response.status_code == 200:
            reply = response.json()["reply"]

            # Update conversation history for context memory
            st.session_state.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            st.session_state.conversation_history.append({
                "role": "assistant",
                "content": reply
            })
            return reply
        else:
            return "Sorry, something went wrong. Please try again."
    except Exception:
        return "Cannot connect to the server. Make sure FastAPI is running."


def get_menu_items():
    try:
        response = requests.get(f"{API_BASE}/menu/items")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []


def get_categories():
    try:
        response = requests.get(f"{API_BASE}/menu/categories")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []


# ─── Sidebar ──────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/color/96/restaurant.png", width=80)
    st.title("La Maison")
    st.caption("Your AI Menu Assistant")
    st.divider()

    st.markdown("### 💬 Quick Questions")
    quick_questions = [
        "What are your vegan options?",
        "Which dishes are gluten-free?",
        "What is the spiciest dish?",
        "Show me vegetarian options",
        "Which dishes contain nuts?",
        "What are your cheapest dishes?",
    ]
    for q in quick_questions:
        if st.button(q, use_container_width=True):
            st.session_state.quick_question = q

    st.divider()
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_history = []
        st.rerun()


# ─── Main Layout ──────────────────────────────────────────────────
tab1, tab2 = st.tabs(["💬 Chat with Assistant", "📋 Browse Menu"])


# ─── Tab 1: Chat ──────────────────────────────────────────────────
with tab1:
    st.markdown("## 🍽️ Menu Assistant")
    st.caption("Ask me anything about our dishes — ingredients, allergens, dietary options, and more!")

    # Display welcome message
    if not st.session_state.messages:
        with st.chat_message("assistant"):
            st.write("Welcome! I am your menu assistant. Ask me anything about our dishes — ingredients, allergens, dietary options, spice levels, and more. I am here to help you find the perfect meal! 🍽️")

    # Display conversation history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # Handle quick question from sidebar
    if "quick_question" in st.session_state:
        question = st.session_state.pop("quick_question")
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = send_message(question)
            st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    # Chat input
    if user_input := st.chat_input("Ask about any dish, allergens, or dietary needs..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = send_message(user_input)
            st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()


# ─── Tab 2: Browse Menu ───────────────────────────────────────────
with tab2:
    st.markdown("## 📋 Our Menu")

    categories = get_categories()
    menu_items = get_menu_items()

    if not menu_items:
        st.warning("Could not load menu. Make sure FastAPI is running.")
    else:
        # Filter by category
        category_names = ["All"] + [c["name"] for c in categories]
        selected = st.selectbox("Filter by Category", category_names)

        filtered = menu_items if selected == "All" else [
            item for item in menu_items
            if item.get("category") and item["category"]["name"] == selected
        ]

        st.caption(f"Showing {len(filtered)} dishes")
        st.divider()

        for item in filtered:
            with st.container():
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"### {item['name']}")
                    if item.get("category"):
                        st.caption(f"{item['cuisine']} · {item['category']['name']}")
                    st.write(item.get("description", ""))

                    # Spicy level
                    spicy_map = {
                        "not spicy": "🟢 Not Spicy",
                        "mild": "🟡 Mild",
                        "medium": "🟠 Medium",
                        "very spicy": "🔴 Very Spicy"
                    }
                    st.caption(spicy_map.get(item.get("spicy_level", ""), ""))

                    # Dietary tags
                    if item.get("dietary_tags"):
                        tags = " ".join([f"`{t['name']}`" for t in item["dietary_tags"]])
                        st.markdown(tags)

                    # Allergens
                    if item.get("allergens"):
                        allergen_list = ", ".join([a["name"] for a in item["allergens"]])
                        st.warning(f"⚠️ Contains: {allergen_list}")

                with col2:
                    st.markdown(f"## ${item['price']:.2f}")

                st.divider()