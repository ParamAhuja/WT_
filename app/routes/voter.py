from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from app.models import Election, Candidate, Vote, AuditLog
from app import db
from datetime import datetime
from app.utils.security import generate_integrity_hash

voter_bp = Blueprint('voter', __name__)

@voter_bp.before_request
def require_login():
    if 'user_id' not in session:
        flash('Authentication required.', 'error')
        return redirect(url_for('auth.login'))

@voter_bp.route('/dashboard')
def dashboard():
    now = datetime.utcnow()
    elections = Election.query.filter_by(status='active').filter(Election.end_time > now).all()
    
    user_votes = Vote.query.filter_by(user_id=session['user_id']).all()
    voted_election_ids = [v.election_id for v in user_votes]
    
    return render_template('voter_dashboard.html', elections=elections, voted_ids=voted_election_ids, user_votes=user_votes)

@voter_bp.route('/api/vote', methods=['POST'])
def cast_vote():
    data = request.get_json()
    election_id = data.get('election_id')
    candidate_id = data.get('candidate_id')
    user_id = session.get('user_id')
    
    if not election_id or not candidate_id:
        return jsonify({'error': 'Missing data'}), 400
        
    election = Election.query.get(election_id)
    if not election or election.status != 'active' or election.end_time < datetime.utcnow():
        return jsonify({'error': 'Election inactive or expired'}), 400
        
    existing_vote = Vote.query.filter_by(user_id=user_id, election_id=election_id).first()
    if existing_vote:
        log = AuditLog(user_id=user_id, action=f"ANOMALY: Attempted multiple voting in election {election_id}")
        db.session.add(log)
        db.session.commit()
        return jsonify({'error': 'One-vote enforcement: You have already voted in this election.'}), 403
        
    int_hash = generate_integrity_hash(user_id, election_id, candidate_id)
    new_vote = Vote(user_id=user_id, election_id=election_id, candidate_id=candidate_id, integrity_hash=int_hash)
    db.session.add(new_vote)
    
    log = AuditLog(user_id=user_id, action=f"Cast vote in election {election_id}")
    db.session.add(log)
    db.session.commit()
    
    return jsonify({'success': True, 'integrity_hash': int_hash})

