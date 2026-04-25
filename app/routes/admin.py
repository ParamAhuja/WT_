from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models import Election, Candidate, Vote, AuditLog
from app import db
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

@admin_bp.before_request
def require_admin():
    if session.get('role') != 'admin':
        flash('Access denied. Admin clearance required.', 'error')
        return redirect(url_for('public.index'))

@admin_bp.route('/dashboard')
def dashboard():
    elections = Election.query.all()
    total_elections = len(elections)
    total_votes = Vote.query.count()
    return render_template('admin_dashboard.html', elections=elections, total_elections=total_elections, total_votes=total_votes)

@admin_bp.route('/election/create', methods=['POST'])
def create_election():
    title = request.form.get('title')
    description = request.form.get('description')
    end_time_str = request.form.get('end_time')
    
    try:
        end_time = datetime.strptime(end_time_str, '%Y-%m-%dT%H:%M')
        new_election = Election(title=title, description=description, end_time=end_time)
        db.session.add(new_election)
        db.session.commit()
        
        log = AuditLog(user_id=session.get('user_id'), action=f"Created election: {title}")
        db.session.add(log)
        db.session.commit()
        flash('Election created successfully.', 'success')
    except Exception as e:
        flash(f'Error creating election: {e}', 'error')
        
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/election/<int:election_id>/candidate/add', methods=['POST'])
def add_candidate(election_id):
    name = request.form.get('name')
    metadata_info = request.form.get('metadata')
    
    new_candidate = Candidate(election_id=election_id, name=name, metadata_info=metadata_info)
    db.session.add(new_candidate)
    db.session.commit()
    
    log = AuditLog(user_id=session.get('user_id'), action=f"Added candidate {name} to election {election_id}")
    db.session.add(log)
    db.session.commit()
    
    flash('Candidate added successfully.', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/election/<int:election_id>/toggle', methods=['POST'])
def toggle_election(election_id):
    election = Election.query.get_or_404(election_id)
    if election.status == 'active':
        election.status = 'disabled'
    else:
        election.status = 'active'
    db.session.commit()
    
    log = AuditLog(user_id=session.get('user_id'), action=f"Toggled election {election_id} status to {election.status}")
    db.session.add(log)
    db.session.commit()
    
    flash(f'Election status changed to {election.status}.', 'success')
    return redirect(url_for('admin.dashboard'))


