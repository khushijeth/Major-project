import streamlit as st

st.set_page_config(page_title="Login Page | Login", page_icon="🔐", layout="centered")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    /* Background Gradient */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    }
    
    /* Login Card Container */
    [data-testid="stVerticalBlock"] > div:has(div.login-card) {
        background: rgba(255, 255, 255, 0.05);
        padding: 40px;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.4);
    }

    /* Input Fields */
    .stTextInput input {
        border-radius: 10px;
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: white !important;
        border: 1px solid #444 !important;
    }

    /* Button Styling */
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        background: linear-gradient(90deg, #00d2ff 0%, #3a7bd5 100%);
        color: white;
        border: none;
        padding: 10px;
        font-weight: 600;
        letter-spacing: 1px;
        margin-top: 20px;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 210, 255, 0.4);
        color: white;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# initialize database and session state --------------------------------
import database

# create the on‑disk database (table + default user) when the app starts
database.init_db()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIC ----------------
def login():
    """Validate the form fields against the SQLite store."""
    username = st.session_state.get("username", "")
    password = st.session_state.get("password", "")

    if database.validate_user(username, password):
        st.session_state.logged_in = True
        st.session_state.current_user = username
    else:
        st.error("❌ Invalid username or password")

# ---------------- UI ----------------
if not st.session_state.logged_in:
    # Spacer
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Wrapper for the card effect
    with st.container():
        st.markdown('<div class="login-card">', unsafe_allow_html=True)
        
        # Header
        st.markdown("""
            <h1 style='text-align: center; color: white; margin-bottom: 0;'>Login Page</h1>
        """, unsafe_allow_html=True)
        
        # Inputs
        st.text_input("Username", key="username", placeholder="Enter your username")
        st.text_input("Password", type="password", key="password", placeholder="Enter your password")
        
        # Action
        st.button("login", on_click=login)

        # registration helper
        with st.expander("New user? Create an account"):
            st.text_input("Choose a username", key="new_username", placeholder="username")
            st.text_input("Choose a password", type="password", key="new_password", placeholder="password")
            if st.button("Register", key="register"):
                if not st.session_state.new_username or not st.session_state.new_password:
                    st.error("Username and password cannot be empty")
                else:
                    ok = database.add_user(st.session_state.new_username, st.session_state.new_password)
                    if ok:
                        st.success("✅ account created - please log in above")
                    else:
                        st.error("⚠️ username already exists")

        st.markdown('</div>', unsafe_allow_html=True)
else:
    st.success("Redirecting to dashboard...")
    st.switch_page("pages/dashboard.py")