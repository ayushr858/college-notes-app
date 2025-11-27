import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import Document
from app.utils.ocr import extract_text

bp = Blueprint('upload', __name__)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@bp.route('/', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            # Extract text (Async task in production)
            extracted_text = extract_text(file_path, filename.rsplit('.', 1)[1])
            
            doc = Document(
                title=request.form.get('title'),
                subject=request.form.get('subject'),
                semester=request.form.get('semester'),
                branch=request.form.get('branch'),
                unit_chapter=request.form.get('unit_chapter'),
                professor=request.form.get('professor'),
                resource_type=request.form.get('resource_type'),
                tags=request.form.get('tags'),
                file_path=filename,
                file_type=filename.rsplit('.', 1)[1],
                extracted_text=extracted_text,
                uploader=current_user
            )
            
            db.session.add(doc)
            db.session.commit()
            
            flash('File uploaded successfully! Waiting for admin approval.')
            return redirect(url_for('main.index'))
            
    return render_template('upload.html')
