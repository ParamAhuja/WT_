# Voting Management System (VMS)

A demonstrative, full-stack web technologies laboratory project focused on rendering a distributed consensus (voting) system. The application utilizes a minimalist, "research report" aesthetic coupled with a strict IDE-inspired (VS Code) dark theme.

## Architecture & Technology Stack
- **Frontend**: Pure HTML5, CSS3, Vanilla JS
- **Backend**: Python 3.x, Flask (Blueprints for modularity)
- **Database**: SQLite (managed via Flask-SQLAlchemy)
- **Security**: bcrypt password hashing, session management, blockchain-inspired integrity hashing per vote.
- **Visuals**: Chart.js for real-time statistical analytics, Lucide icons.

## Setup Instructions

1. **Clone & Virtual Environment**
   Ensure Python 3.10+ is installed.
   ```ps1
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. **Install Dependencies**
   ```ps1
   pip install Flask Flask-Session Flask-SQLAlchemy bcrypt Werkzeug
   ```

3. **Initialize the Server**
   ```ps1
   python run.py
   ```
   The SQLite database (`voting.db`) is automatically initialized at startup.

## System Workflow & Features

1. **Role-Based Access**: The **first registered user** is automatically elevated to `admin` clearance. Subsequent requests yield standard `voter` privileges.
2. **Election Management**: Admins initialize protocols, set temporal bindings (start/end times), and append candidate identities.
3. **Voting Mechanisms**: Handled securely via asynchronous JS (Fetch API). Rapid/multiple voting attempts trigger system ANOMALY logs.
4. **Integrity Layer**: Each cast vote generates a deterministic SHA-256 hash simulating a cryptographic ledger.
5. **Analytics**: The results page uses Chart.js to poll data without full page regeneration, displaying live consensus extraction.
