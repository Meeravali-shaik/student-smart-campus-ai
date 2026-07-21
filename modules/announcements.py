import streamlit as st
import datetime
from modules.database import read_data, write_data
from modules.utils import log_activity
import uuid

def render_announcements():
    """Renders the announcements page."""
    st.title("Announcements")
    
    # Check if user is admin/faculty to allow creating announcements
    is_admin = st.session_state.get('user_role') in ['Admin', 'Faculty']
    
    announcements = read_data("announcements")
    
    if is_admin:
        with st.expander("➕ Create New Announcement", expanded=False):
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            with st.form("add_announcement_form"):
                title = st.text_input("Title*")
                description = st.text_area("Description*")
                
                col1, col2 = st.columns(2)
                with col1:
                    priority = st.selectbox("Priority", ["Normal", "High", "Critical"])
                with col2:
                    date = st.date_input("Date", datetime.date.today())
                    
                submitted = st.form_submit_button("Post Announcement")
                
                if submitted:
                    if not title or not description:
                        st.error("Please fill in Title and Description.")
                    else:
                        new_id = str(uuid.uuid4())
                        new_announcement = {
                            "id": new_id,
                            "title": title,
                            "description": description,
                            "priority": priority,
                            "date": str(date),
                            "author": st.session_state.get('user_name')
                        }
                        announcements.append(new_announcement)
                        if write_data("announcements", announcements):
                            log_activity("Announcement Added", f"Added announcement: {title}", st.session_state.get('user_email'))
                            st.success("Announcement posted successfully!")
                            st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            
    st.divider()
    
    if announcements:
        # Sort by date (descending)
        announcements.sort(key=lambda x: x['date'], reverse=True)
        
        for ann in announcements:
            priority_color = "red" if ann['priority'] == "Critical" else "orange" if ann['priority'] == "High" else "blue"
            st.markdown(f"<div class='glass-card' style='border-left: 5px solid {priority_color};'>", unsafe_allow_html=True)
            
            col_title, col_action = st.columns([5, 1])
            with col_title:
                st.markdown(f"### {ann['title']}")
                st.markdown(f"**Date:** {ann['date']} | **Priority:** {ann['priority']} | **By:** {ann['author']}")
                st.write(ann['description'])
                
            with col_action:
                if is_admin:
                    if st.button("Delete", key=f"del_{ann['id']}", type="primary"):
                        announcements = [a for a in announcements if a['id'] != ann['id']]
                        if write_data("announcements", announcements):
                            log_activity("Announcement Deleted", f"Deleted announcement: {ann['title']}", st.session_state.get('user_email'))
                            st.rerun()
                            
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("No announcements available.")
