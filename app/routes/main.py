from flask import Blueprint, render_template, request, current_app, send_from_directory, abort
from app.models import Document
from sqlalchemy import or_

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    # Trending/Recent logic can go here
    recent_docs = Document.query.filter_by(is_approved=True).order_by(Document.timestamp.desc()).limit(6).all()
    return render_template('index.html', recent_docs=recent_docs)

@bp.route('/search')
def search():
    query = request.args.get('q', '')
    subject = request.args.get('subject')
    branch = request.args.get('branch')
    
    # Basic search implementation
    # In production with Postgres, use TSVECTOR for full text search on 'extracted_text'
    
    docs_query = Document.query.filter_by(is_approved=True)
    
    if query:
        search_filter = or_(
            Document.title.ilike(f'%{query}%'),
            Document.subject.ilike(f'%{query}%'),
            Document.tags.ilike(f'%{query}%'),
            Document.extracted_text.ilike(f'%{query}%') # Simple LIKE for SQLite dev
        )
        docs_query = docs_query.filter(search_filter)
    
    if subject:
        docs_query = docs_query.filter(Document.subject.ilike(f'%{subject}%'))
    if branch:
        docs_query = docs_query.filter(Document.branch.ilike(f'%{branch}%'))
        
    results = docs_query.all()
    
    return render_template('search.html', results=results, query=query)

@bp.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)

@bp.route('/document/<int:id>')
def view_document(id):
    doc = Document.query.get_or_404(id)
    if not doc.is_approved:
        abort(404)
    return render_template('view_document.html', doc=doc)
