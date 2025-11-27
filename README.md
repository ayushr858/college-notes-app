# College Notes + PYQ Search Engine

A comprehensive web application for students to upload, organize, and search study materials using OCR and full-text search.

## Features
- **User Authentication**: Student and Admin roles.
- **Document Upload**: Support for PDF, Images, DOCX.
- **OCR Integration**: Automatically extracts text from uploaded files for searchability.
- **Advanced Search**: Filter by subject, branch, semester, and search within file content.
- **Admin Dashboard**: Approve uploads and manage content.

## Tech Stack
- **Backend**: Flask, SQLAlchemy, PostgreSQL
- **Frontend**: HTML5, TailwindCSS
- **OCR**: PyMuPDF, Pytesseract

## Setup & Installation

### Prerequisites
- Python 3.8+
- PostgreSQL (optional for dev, required for prod)
- Tesseract OCR installed on your system (for image text extraction)

### Steps
1. **Clone the repository** (if applicable) or navigate to the project folder.

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Environment Variables**:
   Create a `.env` file or set them in your terminal:
   ```bash
   export FLASK_APP=run.py
   export SECRET_KEY='your-secret-key'
   # For SQLite (Development)
   # Default is sqlite:///app.db
   
   # For PostgreSQL (Production)
   # export DATABASE_URL='postgresql://user:password@localhost/dbname'
   ```

5. **Initialize Database**:
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

6. **Run the Application**:
   ```bash
   flask run
   ```
   Access the app at `http://127.0.0.1:5000`.

## Deployment (Render/Railway)

1. **Create a `Procfile`** (already included if needed, or use the command below):
   ```
   web: gunicorn run:app
   ```
   *Note: Add `gunicorn` to `requirements.txt` for production.*

2. **Push to GitHub**.

3. **Connect to Render/Railway**:
   - Select the repository.
   - Add Environment Variable `DATABASE_URL` (provided by the platform's Postgres service).
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn run:app`

## Admin Setup
To create an admin user, you can manually update the database or use the flask shell:
```bash
flask shell
>>> from app import db
>>> from app.models import User
>>> u = User(username='admin', email='admin@example.com', is_admin=True)
>>> u.set_password('admin123')
>>> db.session.add(u)
>>> db.session.commit()
```
