import streamlit as st
import pandas as pd
from modules.database import read_data

def render_history():
    """Renders the system activity history page."""
    st.title("System Activity History")
    
    history = read_data("history")
    
    if history:
        # Reverse history to show latest first
        history.reverse()
        
        df = pd.DataFrame(history)
        
        # Search and Filter
        col1, col2 = st.columns(2)
        with col1:
            search_query = st.text_input("Search Description or User")
        with col2:
            types = ["All"] + list(df['type'].unique())
            type_filter = st.selectbox("Filter by Action Type", types)
            
        if search_query:
            df = df[df['description'].str.contains(search_query, case=False) | df['user'].str.contains(search_query, case=False)]
        if type_filter != "All":
            df = df[df['type'] == type_filter]
            
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("No activity recorded yet.")
