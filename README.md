# Student Smart Campus AI

A modern, production-ready AI-powered Smart Campus Student Management System built using Python and Streamlit with a beautiful Glassmorphism UI.

## Features
- **Authentication**: Secure login and registration with bcrypt password hashing.
- **Modern Dashboard**: High-level statistics, pie charts for attendance, and recent activities.
- **Student Management**: Full CRUD (Create, Read, Update, Delete) operations for students.
- **Attendance Tracking**: Date-wise attendance entry and historical percentage calculation.
- **Announcements & Notices**: Bulletin board system for priority announcements and category-based notices.
- **System History**: Automated tracking of all activities.
- **Pure JSON Database**: Lightweight, no external database dependencies required.

## Architecture

```mermaid
graph TD
    A[app.py Main Entry] --> B[auth.py Authentication]
    A --> C[dashboard.py Dashboard]
    A --> D[students.py Student Mgmt]
    A --> E[attendance.py Attendance]
    A --> F[announcements.py Announcements]
    A --> G[notices.py Notices]
    A --> H[history.py Activity Log]
    B --> I[(database.py JSON File Ops)]
    C --> I
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[users.json]
    I --> K[students.json]
    I --> L[attendance.json]
    I --> M[announcements.json]
    I --> N[notices.json]
    I --> O[history.json]
```

## Folder Structure

```
student-smart-campus-ai/
│
├── app.py
├── requirements.txt
├── README.md
├── render.yaml
│
├── assets/
│   ├── logo.png
│   └── styles.css
│
├── database/
│   ├── users.json
│   ├── students.json
│   ├── attendance.json
│   ├── notices.json
│   ├── announcements.json
│   └── history.json
│
└── modules/
    ├── auth.py
    ├── dashboard.py
    ├── students.py
    ├── attendance.py
    ├── notices.py
    ├── announcements.py
    ├── history.py
    ├── utils.py
    └── database.py
```

## Installation & Run Locally

1. **Clone the repository** (if using Git):
   ```bash
   git clone <repo-url>
   cd student-smart-campus-ai
   ```
2. **Install dependencies**:
   Ensure you have Python 3.12 installed.
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

## Deployment on Render

This project is configured for deployment on [Render](https://render.com).

1. Push your code to a GitHub repository.
2. Sign in to Render and create a new **Blueprint Instance**.
3. Connect your GitHub repository.
4. Render will automatically read the `render.yaml` file, provision the web service, configure the `python` environment to version `3.12.0`, and set up a persistent disk mounted at `database/` so that your JSON files are not lost when the instance restarts.

## Environment & Requirements
- Python 3.12
- Streamlit
- Pandas
- Plotly
- Bcrypt

## Future Scope
- Integration with facial recognition for automated attendance.
- Advanced AI predictive modeling for student performance.
- Mobile application sync via FastAPI backend.

## License
MIT License

## Developer
Developed using Google's Antigravity Agent.
