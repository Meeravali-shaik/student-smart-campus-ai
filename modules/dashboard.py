import streamlit as st
import pandas as pd
import plotly.express as px
from modules.database import read_data
from modules.utils import get_ai_insights

def render_dashboard():
    """Renders the main dashboard with statistics and charts."""
    st.title("Welcome to Smart Campus AI")
    st.write(f"Hello, {st.session_state.get('user_name', 'User')}! Here is the latest campus overview.")
    
    students = read_data("students")
    attendance = read_data("attendance")
    announcements = read_data("announcements")
    notices = read_data("notices")
    
    total_students = len(students)
    
    # Calculate today's attendance
    import datetime
    today_str = datetime.datetime.now().strftime("%Y-%m-%d")
    today_attendance = [a for a in attendance if a.get('date') == today_str]
    present_today = len([a for a in today_attendance if a.get('status') == 'Present'])
    absent_today = len([a for a in today_attendance if a.get('status') == 'Absent'])
    
    # Top metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.metric("Total Students", total_students)
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.metric("Present Today", present_today)
        st.markdown("</div>", unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.metric("Absent Today", absent_today)
        st.markdown("</div>", unsafe_allow_html=True)
    with col4:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.metric("Active Notices", len(notices))
        st.markdown("</div>", unsafe_allow_html=True)
        
    st.divider()
    
    # AI Insights section
    st.subheader("🤖 AI Insights & Suggestions")
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    insights = get_ai_insights()
    for insight in insights:
        st.write(f"- {insight}")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Charts
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Attendance Distribution (Today)")
        if present_today > 0 or absent_today > 0:
            fig1 = px.pie(
                values=[present_today, absent_today], 
                names=['Present', 'Absent'], 
                color_discrete_sequence=['#2ecc71', '#e74c3c'],
                hole=0.4
            )
            fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig1, use_container_width=True)
        else:
            st.info("No attendance recorded for today.")
            
    with col_chart2:
        st.subheader("Department Distribution")
        if students:
            df = pd.DataFrame(students)
            dept_counts = df['department'].value_counts().reset_index()
            dept_counts.columns = ['Department', 'Count']
            fig2 = px.bar(
                dept_counts, 
                x='Department', 
                y='Count',
                color='Department',
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No students registered yet.")
            
    # Recent elements
    col_lists1, col_lists2 = st.columns(2)
    with col_lists1:
        st.subheader("Recent Announcements")
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        if announcements:
            for a in announcements[-3:]:
                st.markdown(f"**{a['title']}** ({a['date']}) - {a['priority']} Priority")
        else:
            st.write("No recent announcements.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_lists2:
        st.subheader("Recent Students")
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        if students:
            for s in students[-3:]:
                st.write(f"🎓 {s['name']} - {s['department']} (Year {s['year']})")
        else:
            st.write("No students available.")
        st.markdown("</div>", unsafe_allow_html=True)
