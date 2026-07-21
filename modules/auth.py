import streamlit as st
import bcrypt
from modules.database import read_data, write_data
from modules.utils import log_activity

def hash_password(password):
    """Hashes a password using bcrypt."""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed):
    """Verifies a password against its hash."""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def login_user(email, password):
    """Authenticates a user and sets session state."""
    users = read_data("users")
    for user in users:
        if user['email'] == email:
            if check_password(password, user['password']):
                st.session_state['logged_in'] = True
                st.session_state['user_email'] = email
                st.session_state['user_name'] = user['name']
                st.session_state['user_role'] = user['role']
                log_activity("Login", f"User {user['name']} logged in.", email)
                return True
    return False

def register_user(name, email, phone, department, role, password):
    """Registers a new user after validation."""
    users = read_data("users")
    
    # Prevent duplicate emails
    for user in users:
        if user['email'] == email:
            return False, "Email already registered."
            
    hashed_pw = hash_password(password)
    
    new_user = {
        "name": name,
        "email": email,
        "phone": phone,
        "department": department,
        "role": role,
        "password": hashed_pw
    }
    
    users.append(new_user)
    if write_data("users", users):
        log_activity("Register", f"New user {name} registered.", email)
        return True, "Registration successful."
    return False, "Failed to write database."

def logout_user():
    """Logs out the current user."""
    email = st.session_state.get('user_email', 'Unknown')
    log_activity("Logout", f"User logged out.", email)
    st.session_state['logged_in'] = False
    st.session_state['user_email'] = None
    st.session_state['user_name'] = None
    st.session_state['user_role'] = None
    
def show_login_page():
    """Renders the login page."""
    st.markdown("<h2 class='login-header'>Smart Campus Login</h2>", unsafe_allow_html=True)
    
    with st.container():
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_pass")
        st.checkbox("Remember Me")
        
        if st.button("Login", use_container_width=True):
            if not email or not password:
                st.error("Please fill in all fields.")
            else:
                if login_user(email, password):
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid email or password.")
                    
        st.markdown("<div style='text-align: center; margin-top: 1rem;'><a href='#'>Forgot Password?</a></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

def show_register_page():
    """Renders the registration page."""
    st.markdown("<h2 class='login-header'>Register New User</h2>", unsafe_allow_html=True)
    
    with st.container():
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name")
            phone = st.text_input("Phone")
            role = st.selectbox("Role", ["Student", "Faculty", "Admin"])
        with col2:
            email = st.text_input("Email")
            department = st.selectbox("Department", ["Computer Science", "Electrical", "Mechanical", "Civil", "Management"])
            
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        
        if st.button("Register", use_container_width=True):
            if not all([name, email, phone, department, role, password, confirm_password]):
                st.error("Please fill in all fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            else:
                success, msg = register_user(name, email, phone, department, role, password)
                if success:
                    st.success(msg + " Please login.")
                else:
                    st.error(msg)
                    
        st.markdown("</div>", unsafe_allow_html=True)
