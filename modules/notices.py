import streamlit as st
import datetime
from modules.database import read_data, write_data
from modules.utils import log_activity
import uuid

def render_notices():
    """Renders the notices board page."""
    st.title("Campus Notices")
    
    is_admin = st.session_state.get('user_role') in ['Admin', 'Faculty']
    notices = read_data("notices")
    
    if is_admin:
        with st.expander("➕ Upload New Notice", expanded=False):
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            with st.form("add_notice_form"):
                title = st.text_input("Notice Title*")
                description = st.text_area("Notice Details*")
                
                col1, col2 = st.columns(2)
                with col1:
                    category = st.selectbox("Category", ["Academic", "Administrative", "Events", "Sports", "Other"])
                with col2:
                    date = st.date_input("Date", datetime.date.today())
                    
                submitted = st.form_submit_button("Upload Notice")
                
                if submitted:
                    if not title or not description:
                        st.error("Please fill in Title and Details.")
                    else:
                        new_id = str(uuid.uuid4())
                        new_notice = {
                            "id": new_id,
                            "title": title,
                            "description": description,
                            "category": category,
                            "date": str(date),
                            "author": st.session_state.get('user_name')
                        }
                        notices.append(new_notice)
                        if write_data("notices", notices):
                            log_activity("Notice Added", f"Added notice: {title}", st.session_state.get('user_email'))
                            st.success("Notice uploaded successfully!")
                            st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            
    st.divider()
    
    # Filter notices
    if notices:
        categories = ["All"] + list(set([n['category'] for n in notices]))
        selected_category = st.selectbox("Filter by Category", categories)
        
        filtered_notices = notices if selected_category == "All" else [n for n in notices if n['category'] == selected_category]
        
        if filtered_notices:
            filtered_notices.sort(key=lambda x: x['date'], reverse=True)
            
            for notice in filtered_notices:
                st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
                col_title, col_action = st.columns([5, 1])
                
                with col_title:
                    st.markdown(f"#### 📌 {notice['title']}")
                    st.markdown(f"**Category:** {notice['category']} | **Date:** {notice['date']}")
                    st.write(notice['description'])
                    
                with col_action:
                    if is_admin:
                        if st.button("Delete", key=f"del_notice_{notice['id']}", type="primary"):
                            notices = [n for n in notices if n['id'] != notice['id']]
                            if write_data("notices", notices):
                                log_activity("Notice Deleted", f"Deleted notice: {notice['title']}", st.session_state.get('user_email'))
                                st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info(f"No notices found for category '{selected_category}'.")
    else:
        st.info("No notices available.")
