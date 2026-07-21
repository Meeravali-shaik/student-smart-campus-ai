import streamlit as st
import os

# Must be the first Streamlit command
st.set_page_config(
    page_title="Student Smart Campus AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

from modules.auth import show_login_page, show_register_page, logout_user
from modules.dashboard import render_dashboard
from modules.students import render_students
from modules.attendance import render_attendance
from modules.announcements import render_announcements
from modules.notices import render_notices
from modules.history import render_history
from modules.utils import load_css, get_base64_of_bin_file

# Initialize Session State
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'user_role' not in st.session_state:
    st.session_state['user_role'] = None

# Load Custom CSS
load_css("assets/styles.css")

def main():
    if not st.session_state['logged_in']:
        # Authentication Pages
        auth_mode = st.sidebar.radio("Navigation", ["Login", "Register"])
        
        # Display Logo
        logo_path = "assets/logo.png"
        if os.path.exists(logo_path):
            st.sidebar.image(logo_path, use_column_width=True)
            
        if auth_mode == "Login":
            show_login_page()
        else:
            show_register_page()
    else:
        # Main Application Pages (After Login)
        st.sidebar.title(f"🎓 Smart Campus AI")
        st.sidebar.write(f"**Welcome, {st.session_state.get('user_name', 'User')}**")
        st.sidebar.write(f"*{st.session_state.get('user_role', 'Role')}*")
        
        st.sidebar.divider()
        
        pages = ["Dashboard", "Students", "Attendance", "Announcements", "Notices", "History"]
        selection = st.sidebar.radio("Go to", pages)
        
        st.sidebar.divider()
        if st.sidebar.button("Logout", use_container_width=True):
            logout_user()
            st.rerun()
            
        # Route to the selected page
        if selection == "Dashboard":
            render_dashboard()
        elif selection == "Students":
            render_students()
        elif selection == "Attendance":
            render_attendance()
        elif selection == "Announcements":
            render_announcements()
        elif selection == "Notices":
            render_notices()
        elif selection == "History":
            render_history()

if __name__ == "__main__":
    main()
