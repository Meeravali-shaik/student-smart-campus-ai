import streamlit as st
import pandas as pd
import datetime
from modules.database import read_data, write_data
from modules.utils import log_activity

def render_attendance():
    """Renders the attendance management page."""
    st.title("Attendance Management")
    
    tab1, tab2 = st.tabs(["Mark Attendance", "Attendance Report"])
    
    students = read_data("students")
    attendance = read_data("attendance")
    
    with tab1:
        st.subheader("Mark Daily Attendance")
        
        if not students:
            st.warning("No students available. Please add students first.")
            return
            
        col1, col2 = st.columns(2)
        with col1:
            selected_date = st.date_input("Select Date", datetime.date.today())
        with col2:
            df = pd.DataFrame(students)
            departments = ["All"] + list(df['department'].unique())
            dept_filter = st.selectbox("Department", departments)
            
        if dept_filter != "All":
            filtered_students = [s for s in students if s['department'] == dept_filter]
        else:
            filtered_students = students
            
        if filtered_students:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            
            with st.form("attendance_form"):
                st.write(f"Marking attendance for **{selected_date}**")
                
                attendance_status = {}
                for s in filtered_students:
                    col_id, col_name, col_status = st.columns([1, 2, 1])
                    with col_id:
                        st.write(s['student_id'])
                    with col_name:
                        st.write(s['name'])
                    with col_status:
                        # Check if already marked
                        existing = next((a for a in attendance if a['student_id'] == s['student_id'] and a['date'] == str(selected_date)), None)
                        default_val = existing['status'] == 'Present' if existing else False
                        attendance_status[s['student_id']] = st.checkbox("Present", value=default_val, key=f"att_{s['student_id']}")
                        
                submitted = st.form_submit_button("Save Attendance")
                
                if submitted:
                    # Remove old records for this date and these students to avoid duplicates
                    new_attendance = [a for a in attendance if not (a['date'] == str(selected_date) and any(s['student_id'] == a['student_id'] for s in filtered_students))]
                    
                    for s in filtered_students:
                        status = "Present" if attendance_status[s['student_id']] else "Absent"
                        new_attendance.append({
                            "student_id": s['student_id'],
                            "date": str(selected_date),
                            "status": status,
                            "department": s['department']
                        })
                        
                    if write_data("attendance", new_attendance):
                        log_activity("Attendance Saved", f"Saved attendance for {len(filtered_students)} students on {selected_date}.", st.session_state.get('user_email'))
                        st.success("Attendance saved successfully!")
                        st.rerun()
                        
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info("No students found for the selected department.")
            
    with tab2:
        st.subheader("Attendance Statistics")
        if attendance:
            df_att = pd.DataFrame(attendance)
            
            report_type = st.selectbox("Report Type", ["Daily Summary", "Student Summary"])
            
            if report_type == "Daily Summary":
                date_filter = st.date_input("Filter by Date", datetime.date.today(), key="report_date")
                daily_data = df_att[df_att['date'] == str(date_filter)]
                
                if not daily_data.empty:
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Total Marked", len(daily_data))
                    col2.metric("Present", len(daily_data[daily_data['status'] == 'Present']))
                    col3.metric("Absent", len(daily_data[daily_data['status'] == 'Absent']))
                    
                    st.dataframe(daily_data, use_container_width=True)
                else:
                    st.info(f"No attendance data found for {date_filter}.")
                    
            else:
                student_ids = list(df_att['student_id'].unique())
                student_names = {s['student_id']: s['name'] for s in students}
                
                selected_sid = st.selectbox("Select Student", student_ids, format_func=lambda x: f"{x} - {student_names.get(x, 'Unknown')}")
                
                student_data = df_att[df_att['student_id'] == selected_sid]
                
                if not student_data.empty:
                    total = len(student_data)
                    present = len(student_data[student_data['status'] == 'Present'])
                    percentage = (present / total) * 100 if total > 0 else 0
                    
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Total Classes", total)
                    col2.metric("Classes Attended", present)
                    col3.metric("Attendance %", f"{percentage:.2f}%")
                    
                    st.dataframe(student_data, use_container_width=True)
        else:
            st.info("No attendance records found.")
