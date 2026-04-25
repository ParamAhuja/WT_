from app import create_app, db
from app.models import User, Election, Candidate
import bcrypt
from datetime import datetime, timedelta

app = create_app()

def init_demo_data():
    with app.app_context():
        db.create_all()
        
        if not User.query.filter_by(username='admin').first():
            admin_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt())
            admin = User(username='admin', password_hash=admin_hash, role='admin')
            db.session.add(admin)
            
        if not User.query.filter_by(username='user').first():
            user_hash = bcrypt.hashpw('user123'.encode('utf-8'), bcrypt.gensalt())
            user = User(username='user', password_hash=user_hash, role='voter')
            db.session.add(user)
            
        if not Election.query.filter_by(title='Demo Election: Future Tech Stack').first():
            election = Election(
                title='Demo Election: Future Tech Stack',
                description='Vote for the primary technology stack to be adopted for our next major software architecture overhaul. Consider factors like scalability, developer experience, and ecosystem maturity.',
                start_time=datetime.utcnow() - timedelta(days=1),
                end_time=datetime.utcnow() + timedelta(days=7),
                status='active'
            )
            db.session.add(election)
            db.session.commit()
            
            c1 = Candidate(election_id=election.id, name='Rust + WebAssembly', metadata_info='Focus on performance, memory safety, and portability. High learning curve.')
            c2 = Candidate(election_id=election.id, name='Go + HTMX', metadata_info='Simplicity, fast compilation, and hypermedia-driven interfaces. Minimal JS.')
            c3 = Candidate(election_id=election.id, name='Python + FastAPI', metadata_info='Rapid development, great ecosystem for AI/ML integration, async capabilities.')
            c4 = Candidate(election_id=election.id, name='Node.js + Next.js', metadata_info='Unified JavaScript stack, massive ecosystem, excellent SSR/SSG features.')
            
            db.session.add_all([c1, c2, c3, c4])
            
        db.session.commit()

init_demo_data()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
