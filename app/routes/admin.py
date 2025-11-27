from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app import db
from app.models import Document

bp = Blueprint('admin', __name__)

@bp.before_request
def restrict_to_admin():
    if not current_user.is_authenticated or not current_user.is_admin:
        abort(403)

@bp.route('/')
def dashboard():
    pending_docs = Document.query.filter_by(is_approved=False).all()
    return render_template('admin_dashboard.html', pending_docs=pending_docs)

@bp.route('/approve/<int:id>')
def approve_document(id):
    doc = Document.query.get_or_404(id)
    doc.is_approved = True
    db.session.commit()
    flash(f'Document "{doc.title}" approved.')
    return redirect(url_for('admin.dashboard'))

@bp.route('/delete/<int:id>')
def delete_document(id):
    doc = Document.query.get_or_404(id)
    db.session.delete(doc)
    db.session.commit()
    flash(f'Document "{doc.title}" deleted.')
    return redirect(url_for('admin.dashboard'))
