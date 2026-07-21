import streamlit as st
import base64
from datetime import datetime
from modules.database import read_data, write_data

def load_css(file_name):
    """Loads a CSS file and injects it into Streamlit."""
    try:
        with open(file_name, 'r') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except Exception as e:
        pass

def get_base64_of_bin_file(bin_file):
    """Reads a binary file and returns the base64 string."""
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except Exception:
        return ""

def log_activity(activity_type, description, user_email):
    """Logs an activity into history.json."""
    history = read_data("history")
    
    new_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": activity_type,
        "description": description,
        "user": user_email
    }
    
    history.append(new_entry)
    write_data("history", history)

def get_ai_insights():
    """Generates basic AI insights based on attendance and student data."""
    students = read_data("students")
    attendance = read_data("attendance")
    
    if not students:
        return ["Not enough data to generate insights."]
        
    insights = []
    
    # Calculate attendance percentages
    student_stats = {}
    for student in students:
        student_stats[student['student_id']] = {'name': student['name'], 'present': 0, 'total': 0, 'department': student['department']}
        
    for record in attendance:
        student_id = record['student_id']
        if student_id in student_stats:
            student_stats[student_id]['total'] += 1
            if record['status'] == 'Present':
                student_stats[student_id]['present'] += 1
                
    # Check for low attendance and department stats
    dept_attendance = {}
    low_attendance_warnings = []
    
    for sid, stats in student_stats.items():
        if stats['total'] > 0:
            perc = (stats['present'] / stats['total']) * 100
            
            # Department tracking
            dept = stats['department']
            if dept not in dept_attendance:
                dept_attendance[dept] = {'present': 0, 'total': 0}
            dept_attendance[dept]['present'] += stats['present']
            dept_attendance[dept]['total'] += stats['total']
            
            # Low attendance warning
            if perc < 75:
                low_attendance_warnings.append(f"{stats['name']} ({sid}) has {perc:.1f}% attendance.")
                
    if low_attendance_warnings:
        insights.append(f"⚠️ Warning: {len(low_attendance_warnings)} student(s) have attendance below 75%.")
        
    if dept_attendance:
        best_dept = max(dept_attendance.items(), key=lambda x: x[1]['present'] / x[1]['total'] if x[1]['total'] > 0 else 0)
        best_perc = (best_dept[1]['present'] / best_dept[1]['total']) * 100 if best_dept[1]['total'] > 0 else 0
        insights.append(f"🏆 {best_dept[0]} department has the highest attendance ({best_perc:.1f}%).")
        
    # Recent activity summary
    history = read_data("history")
    if history:
        recent_logins = len([h for h in history[-20:] if h['type'] == 'Login'])
        insights.append(f"📊 There have been {recent_logins} logins in the last 20 activities.")
        
    if not insights:
        insights.append("System is running smoothly. Accumulate more data for deeper insights.")
        
    return insights
