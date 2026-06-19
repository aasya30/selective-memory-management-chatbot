import streamlit as st
import time

from chatbot import generate_response
from memory_manager import (
    get_memories,
    store_memory,
    get_forgotten_memories,
    delete_memory
)

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Selective Memory Chatbot",
    layout="wide"
)

# =========================================================
# THEME TOGGLE
# =========================================================

dark_mode = st.sidebar.toggle(
    "🌙 Dark Mode",
    value=False
)

if dark_mode:
    theme = "Dark Mode"
else:
    theme = "Light Mode"

# =========================================================
# THEME COLORS
# =========================================================

if theme == "Dark Mode":

    background = "linear-gradient(to right, #141E30, #243B55)"

    text_color = "#FFFFFF"

    glass_bg = "rgba(255,255,255,0.08)"

    user_bubble = "rgba(46,125,50,0.75)"

    bot_bubble = "rgba(255,255,255,0.08)"

    sidebar_bg = "rgba(20,20,20,0.78)"

    input_bg = "rgba(255,255,255,0.08)"

    glow_color = "rgba(0,255,255,0.18)"

else:

    background = "linear-gradient(to right, #FDFCFB, #E2D1C3)"

    text_color = "#3E3E3E"

    glass_bg = "rgba(255,255,255,0.45)"

    user_bubble = "rgba(216,195,165,0.8)"

    bot_bubble = "rgba(255,255,255,0.55)"

    sidebar_bg = "rgba(255,255,255,0.42)"

    input_bg = "rgba(255,255,255,0.6)"

    glow_color = "rgba(164,117,81,0.18)"

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(f"""
<style>

/* =====================================================
MAIN APP
===================================================== */

.stApp {{

    background: {background};

    color: {text_color};

    transition:
        background 0.8s ease,
        color 0.8s ease;
}}

/* =====================================================
GLOBAL TEXT COLOR FIX
===================================================== */

html,
body,
p,
span,
label,
div,
h1,
h2,
h3,
h4,
h5,
h6,
li,
ul,
ol,
small,
strong,
em,
[data-testid="stMarkdownContainer"],
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="metric-container"] {{

    color: {text_color} !important;
}}

/* =====================================================
GLASSMORPHISM CONTAINERS
===================================================== */

.glass {{

    background: {glass_bg};

    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);

    border-radius: 20px;

    padding: 18px;

    margin-bottom: 15px;

    border:
        1px solid rgba(255,255,255,0.15);

    box-shadow:
        0 8px 32px rgba(0,0,0,0.18);

    animation:
        fadeIn 0.6s ease-in-out;

    transition:
        all 0.4s ease;
}}

/* Hover Neon Glow */

.glass:hover {{

    transform:
        translateY(-2px);

    box-shadow:
        0 0 25px {glow_color};
}}

/* =====================================================
CHAT BUBBLES
===================================================== */

.chat-user {{

    background: {user_bubble};

    padding: 14px;

    border-radius: 18px;

    margin-bottom: 12px;

    color: {text_color};

    transition:
        transform 0.3s ease;
}}

.chat-user:hover {{

    transform:
        scale(1.02);
}}

.chat-bot {{

    background: {bot_bubble};

    padding: 14px;

    border-radius: 18px;

    margin-bottom: 12px;

    color: {text_color};

    transition:
        transform 0.3s ease;
}}

.chat-bot:hover {{

    transform:
        scale(1.02);
}}

/* =====================================================
SIDEBAR
===================================================== */

section[data-testid="stSidebar"] {{

    background: {sidebar_bg};

    backdrop-filter: blur(12px);

    transition:
        all 0.5s ease;
}}

/* Sidebar Text */

section[data-testid="stSidebar"] * {{

    color: {text_color} !important;
}}

/* =====================================================
INPUT BOX
===================================================== */

.stTextInput > div > div > input {{

    background: {input_bg};

    color: {text_color};

    border-radius: 15px;

    border: none;

    padding: 12px;

    transition:
        all 0.3s ease;
}}

.stTextInput > div > div > input:focus {{

    box-shadow:
        0 0 15px {glow_color};
}}

/* =====================================================
BUTTONS
===================================================== */

.stButton > button {{

    border-radius: 12px;

    background:
        linear-gradient(
            to right,
            #A47551,
            #C89F7B
        );

    color: white !important;

    border: none;

    transition:
        all 0.3s ease;

    box-shadow:
        0 0 10px rgba(0,0,0,0.2);
}}

.stButton > button:hover {{

    transform:
        scale(1.05);

    box-shadow:
        0 0 20px rgba(255,255,255,0.35);
}}

/* =====================================================
METRICS
===================================================== */

[data-testid="metric-container"] {{

    color: {text_color} !important;

    border-radius: 16px;

    padding: 12px;

    transition:
        transform 0.3s ease,
        box-shadow 0.3s ease;

    background: {glass_bg};

    backdrop-filter: blur(10px);
}}

[data-testid="metric-container"]:hover {{

    transform:
        scale(1.03);

    box-shadow:
        0 0 20px {glow_color};
}}

/* =====================================================
TYPING ANIMATION
===================================================== */

.typing {{

    font-style: italic;

    opacity: 0.8;

    animation:
        blink 1s infinite;
}}

@keyframes blink {{

    0% {{
        opacity: 0.3;
    }}

    50% {{
        opacity: 1;
    }}

    100% {{
        opacity: 0.3;
    }}
}}

/* =====================================================
FADE IN ANIMATION
===================================================== */

@keyframes fadeIn {{

    from {{

        opacity: 0;

        transform:
            translateY(10px);
    }}

    to {{

        opacity: 1;

        transform:
            translateY(0);
    }}
}}

/* =====================================================
SMOOTH SCROLL
===================================================== */

html {{

    scroll-behavior: smooth;
}}

/* =====================================================
FLOATING INPUT SPACE
===================================================== */

.block-container {{

    padding-bottom: 8rem;
}}

</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================

if dark_mode:
    mode_icon = "🌙"
else:
    mode_icon = "🌞"

st.markdown(f"""
<div class='glass'>
    <h1>{mode_icon} Selective Memory Management Chatbot</h1>
    <p>Cognitive-Inspired Adaptive Memory System</p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# SESSION STATE
# =========================================================

if "pending_memory" not in st.session_state:
    st.session_state.pending_memory = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# =========================================================
# MEMORY DATA
# =========================================================

memories = get_memories()
forgotten = get_forgotten_memories()

# =========================================================
# MEMORY DASHBOARD
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🧠 Stored Memories",
        len(memories)
    )

with col2:
    st.metric(
        "🗑 Forgotten Memories",
        len(forgotten)
    )

with col3:

    avg_importance = 0

    if memories:

        avg_importance = round(
            sum(m[1] for m in memories) / len(memories),
            2
        )

    st.metric(
        "⭐ Avg Importance",
        avg_importance
    )

# =========================================================
# CLEAR CHAT
# =========================================================

if st.button("🗑 Clear Chat"):

    st.session_state.chat_history = []

    st.rerun()

# =========================================================
# CHAT HISTORY
# =========================================================

st.subheader("💬 Conversation")

for sender, message in st.session_state.chat_history:

    if sender == "user":

        st.markdown(
            f"""
            <div class="chat-user glass">
                🧑 <b>You:</b><br>{message}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="chat-bot glass">
                🤖 <b>Bot:</b><br>{message}
            </div>
            """,
            unsafe_allow_html=True
        )

# =========================================================
# CHAT INPUT
# =========================================================

with st.form(
    "chat_form",
    clear_on_submit=True
):

    user_input = st.text_input(
        "Type your message..."
    )

    submitted = st.form_submit_button(
        "Send"
    )

    if submitted and user_input:

        st.session_state.chat_history.append(
            ("user", user_input)
        )

        typing_placeholder = st.empty()

        typing_placeholder.markdown(
            """
            <div class='typing'>
                🤖 Bot is typing...
            </div>
            """,
            unsafe_allow_html=True
        )

        time.sleep(1)

        result = generate_response(user_input)

        typing_placeholder.empty()

        st.session_state.chat_history.append(
            ("bot", result["response"])
        )

        if result["needs_confirmation"]:

            st.session_state.pending_memory = result["memory"]

        else:

            st.session_state.pending_memory = None

        st.rerun()

# =========================================================
# MEMORY CONFIRMATION
# =========================================================

if st.session_state.pending_memory:

    st.warning(
        "This memory may not be highly important long-term.\n\n"
        "Should I remember it?"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("✅ Yes"):

            store_memory(
                st.session_state.pending_memory,
                5
            )

            st.success(
                "Memory stored successfully."
            )

            st.session_state.pending_memory = None

            st.rerun()

    with col2:

        if st.button("❌ No"):

            st.warning(
                "Memory ignored."
            )

            st.session_state.pending_memory = None

            st.rerun()

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🧠 Stored Memories")

if memories:

    for content, importance, created_at in memories:

        st.sidebar.markdown(
            "### 📝 Memory"
        )

        st.sidebar.write(content)

        st.sidebar.caption(
            f"Importance: {importance}"
        )

        st.sidebar.caption(
            f"Created: {created_at}"
        )

        if st.sidebar.button(
            "🗑 Delete Memory",
            key=content
        ):

            delete_memory(content)

            st.sidebar.success(
                "Memory deleted."
            )

            st.rerun()

        st.sidebar.markdown("---")

else:

    st.sidebar.write(
        "No memories stored yet."
    )

# =========================================================
# FORGOTTEN MEMORIES
# =========================================================

st.sidebar.title("🗑 Forgotten Memories")

if forgotten:

    for content, deleted_at in forgotten:

        st.sidebar.write(
            f"• {content}"
        )

        st.sidebar.caption(
            f"Forgotten At: {deleted_at}"
        )

else:

    st.sidebar.write(
        "No forgotten memories."
    )