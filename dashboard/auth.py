import streamlit as st
import streamlit.components.v1 as components
from db_utils import *
import hashlib

# Initialize database
init_db()

def hash_password(password):
    # In production, use a proper password hashing library like bcrypt
    return hashlib.sha256(password.encode()).hexdigest()

def show_login_page():
    st.title("🔐 Login to CO₂ Dashboard")
    
    # Add some styling
    st.markdown("""
    <style>
        .login-container {
            max-width: 400px;
            margin: 0 auto;
            padding: 2rem;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
            backdrop-filter: blur(4px);
            -webkit-backdrop-filter: blur(4px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        .stButton>button {
            width: 100%;
            margin-top: 1rem;
        }
    </style>
    """, unsafe_allow_html=True)
    
    with st.container():
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("👤 Username")
            password = st.text_input("🔒 Password", type="password")
            submit_button = st.form_submit_button("Login")
            
            if submit_button:
                if not username or not password:
                    st.error("❌ Please enter both username and password")
                    return
                    
                hashed_password = hash_password(password)
                is_valid, user = verify_user(username, hashed_password)
                
                if is_valid:
                    update_last_login(username)
                    log_auth_attempt(username, True)
                    st.session_state['authenticated'] = True
                    st.session_state['username'] = username
                    st.session_state['show_signup'] = False
                    st.rerun()
                else:
                    log_auth_attempt(username, False)
                    st.error("❌ Invalid username or password")
        
        # Add signup link
        if st.button("Don't have an account? Sign up"):
            st.session_state['show_signup'] = True
            st.rerun()
            
        st.markdown('</div>', unsafe_allow_html=True)

def show_signup_page():
    st.title("✨ Create an Account")
    
    # Add some styling
    st.markdown("""
    <style>
        .signup-container {
            max-width: 500px;
            margin: 0 auto;
            padding: 2rem;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
            backdrop-filter: blur(4px);
            -webkit-backdrop-filter: blur(4px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        .stButton>button {
            width: 100%;
            margin-top: 1rem;
        }
    </style>
    """, unsafe_allow_html=True)
    
    with st.container():
        st.markdown('<div class="signup-container">', unsafe_allow_html=True)
        
        with st.form("signup_form"):
            username = st.text_input("👤 Choose a Username")
            email = st.text_input("📧 Email Address")
            password = st.text_input("🔑 Create a Password", type="password")
            confirm_password = st.text_input("🔒 Confirm Password", type="password")
            submit_button = st.form_submit_button("Create Account")
            
            if submit_button:
                if not all([username, email, password, confirm_password]):
                    st.error("❌ All fields are required")
                    return
                    
                if len(password) < 8:
                    st.error("❌ Password must be at least 8 characters long")
                    return
                    
                if password != confirm_password:
                    st.error("❌ Passwords do not match")
                    return
                    
                hashed_password = hash_password(password)
                success, message = add_user(username, email, hashed_password)
                
                if success:
                    st.success("✅ Account created successfully! Please login.")
                    st.session_state['show_signup'] = False
                    st.session_state['just_signed_up'] = True
                    st.rerun()
                else:
                    st.error(f"❌ {message}")
        
        # Add back to login link
        if st.button("← Back to Login"):
            st.session_state['show_signup'] = False
            st.rerun()
            
        st.markdown('</div>', unsafe_allow_html=True)
