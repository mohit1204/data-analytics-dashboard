import streamlit as st
import pandas as pd

# 1. PAGE CONFIG
st.set_page_config(page_title="Sales Dashboard", layout="centered")

# 2. CUSTOM UI (CSS)
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to right, #1f4037, #99f2c8);
    }
    .title {
        font-size:40px;
        font-weight: bold;
        color: white;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtitle {
        font-size:20px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    /* Style for all buttons */
    div.stButton > button {
        background-color: black;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        border: none;
    }
    div.stButton > button:hover {
        color: #99f2c8;
        border: 1px solid white;
    }
    </style>
""", unsafe_allow_html=True)

# 3. CONSTANTS & STATE
USERNAME = "MOHIT"
PASSWORD = "Mohit#12"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "page" not in st.session_state:
    st.session_state.page = "front"

# 4. PAGE FUNCTIONS
def login_page():
    st.markdown('<p class="title">🔐 Login Page</p>', unsafe_allow_html=True)
    
    # Using a container for a centered look
    with st.container():
        user_input = st.text_input("Username")
        pass_input = st.text_input("Password", type="password")
        
        if st.button("Login"):
            if user_input == USERNAME and pass_input == PASSWORD:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid Username or Password ❌")

def front_page():
    st.markdown('<p class="title">🏠 Welcome to Dashboard</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Analyze your sales data easily</p>', unsafe_allow_html=True)

    if st.button("Go to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()
    
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

def dashboard_page():
    st.markdown('<p class="title">📊 Sales Dashboard</p>', unsafe_allow_html=True)
    
    if st.button("⬅ Back to Home"):
        st.session_state.page = "front"
        st.rerun()

    try:
        # Load Data
        data = pd.read_csv("sales.csv", encoding='latin1')
        
        st.subheader("Data Preview")
        st.dataframe(data.head()) # dataframe looks cleaner than st.write

        # Visuals
        if 'Category' in data.columns and 'Sales' in data.columns:
            st.subheader("Sales by Category")
            category_sales = data.groupby('Category')['Sales'].sum()
            st.bar_chart(category_sales)
        else:
            st.warning("Ensure your CSV has 'Category' and 'Sales' columns.")
            
    except FileNotFoundError:
        st.error("Missing 'sales.csv' file in the directory!")

# 5. NAVIGATION LOGIC
if not st.session_state.logged_in:
    login_page()
else:
    if st.session_state.page == "front":
        front_page()
    elif st.session_state.page == "dashboard":
        dashboard_page()