from flask import Blueprint, render_template, request, jsonify
from app.models import Election, Candidate, Vote
from app import db

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    return render_template('index.html')

@public_bp.route('/results')
def results():
    elections = Election.query.all()
    return render_template('results.html', elections=elections)

@public_bp.route('/api/results/<int:election_id>')
def api_results(election_id):
    election = Election.query.get_or_404(election_id)
    candidates = Candidate.query.filter_by(election_id=election_id).all()
    
    data = {
        'title': election.title,
        'labels': [],
        'votes': []
    }
    
    for candidate in candidates:
        vote_count = Vote.query.filter_by(candidate_id=candidate.id).count()
        data['labels'].append(candidate.name)
        data['votes'].append(vote_count)
        
    return jsonify(data)

