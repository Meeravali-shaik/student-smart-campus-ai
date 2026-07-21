import streamlit as st
import pandas as pd
from modules.database import read_data, write_data
from modules.utils import log_activity

def render_students():
    """Renders the student management page with tabs for different actions."""
    st.title("Student Management")
    
    tab1, tab2, tab3 = st.tabs(["View Students", "Add Student", "Update/Delete Student"])
    
    students = read_data("students")
    
    with tab1:
        st.subheader("Student Directory")
        if students:
            df = pd.DataFrame(students)
            
            # Filtering
            col1, col2 = st.columns(2)
            with col1:
                search_query = st.text_input("Search by Name or ID")
            with col2:
                dept_filter = st.selectbox("Filter by Department", ["All"] + list(df['department'].unique()))
                
            if search_query:
                df = df[df['name'].str.contains(search_query, case=False) | df['student_id'].str.contains(search_query, case=False)]
            if dept_filter != "All":
                df = df[df['department'] == dept_filter]
                
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No students found. Add some students in the 'Add Student' tab.")
            
    with tab2:
        st.subheader("Add New Student")
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        
        with st.form("add_student_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                student_id = st.text_input("Student ID*")
                name = st.text_input("Full Name*")
                department = st.selectbox("Department*", ["Computer Science", "Electrical", "Mechanical", "Civil", "Management"])
                year = st.selectbox("Year*", ["1st", "2nd", "3rd", "4th"])
            with col2:
                section = st.text_input("Section")
                phone = st.text_input("Phone Number")
                email = st.text_input("Email")
                address = st.text_area("Address")
                photo_url = st.text_input("Photo URL (Optional)")
                
            submitted = st.form_submit_button("Save Student")
            if submitted:
                if not student_id or not name or not department or not year:
                    st.error("Please fill in all mandatory (*) fields.")
                else:
                    # Check duplicate ID
                    if any(s['student_id'] == student_id for s in students):
                        st.error(f"Student ID {student_id} already exists.")
                    else:
                        new_student = {
                            "student_id": student_id,
                            "name": name,
                            "department": department,
                            "year": year,
                            "section": section,
                            "phone": phone,
                            "email": email,
                            "address": address,
                            "photo_url": photo_url
                        }
                        students.append(new_student)
                        if write_data("students", students):
                            log_activity("Student Added", f"Added student {name} ({student_id}).", st.session_state.get('user_email'))
                            st.success(f"Student {name} added successfully!")
                            st.rerun()
                        else:
                            st.error("Failed to save student.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with tab3:
        st.subheader("Update or Delete Student")
        if students:
            student_ids = [s['student_id'] for s in students]
            selected_id = st.selectbox("Select Student ID to Update/Delete", student_ids)
            
            student = next((s for s in students if s['student_id'] == selected_id), None)
            
            if student:
                st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
                with st.form("update_student_form"):
                    col1, col2 = st.columns(2)
                    with col1:
                        u_name = st.text_input("Full Name*", value=student['name'])
                        u_dept = st.selectbox("Department*", ["Computer Science", "Electrical", "Mechanical", "Civil", "Management"], index=["Computer Science", "Electrical", "Mechanical", "Civil", "Management"].index(student['department']) if student['department'] in ["Computer Science", "Electrical", "Mechanical", "Civil", "Management"] else 0)
                        u_year = st.selectbox("Year*", ["1st", "2nd", "3rd", "4th"], index=["1st", "2nd", "3rd", "4th"].index(student['year']) if student['year'] in ["1st", "2nd", "3rd", "4th"] else 0)
                    with col2:
                        u_section = st.text_input("Section", value=student.get('section', ''))
                        u_phone = st.text_input("Phone Number", value=student.get('phone', ''))
                        u_email = st.text_input("Email", value=student.get('email', ''))
                        
                    u_address = st.text_area("Address", value=student.get('address', ''))
                    
                    col_btn1, col_btn2 = st.columns(2)
                    with col_btn1:
                        updated = st.form_submit_button("Save Changes")
                    with col_btn2:
                        deleted = st.form_submit_button("Delete Student", type="primary")
                        
                    if updated:
                        student.update({
                            "name": u_name,
                            "department": u_dept,
                            "year": u_year,
                            "section": u_section,
                            "phone": u_phone,
                            "email": u_email,
                            "address": u_address
                        })
                        if write_data("students", students):
                            log_activity("Student Updated", f"Updated student {u_name} ({selected_id}).", st.session_state.get('user_email'))
                            st.success("Student updated successfully!")
                            st.rerun()
                            
                    if deleted:
                        students = [s for s in students if s['student_id'] != selected_id]
                        if write_data("students", students):
                            log_activity("Student Deleted", f"Deleted student ID {selected_id}.", st.session_state.get('user_email'))
                            st.success("Student deleted successfully!")
                            st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info("No students to update or delete.")
