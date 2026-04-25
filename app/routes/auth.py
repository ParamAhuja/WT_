from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models import User, AuditLog
from app import db
import bcrypt

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and bcrypt.checkpw(password.encode('utf-8'), user.password_hash):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            
            log = AuditLog(user_id=user.id, action="User login")
            db.session.add(log)
            db.session.commit()
            
            if user.role == 'admin':
                return redirect(url_for('admin.dashboard'))
            else:
                return redirect(url_for('voter.dashboard'))
        else:
            flash("Invalid credentials.", "error")
            
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user_count = User.query.count()
        role = 'admin' if user_count == 0 else 'voter'
        
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash("Username already taken.", "error")
        else:
            hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            new_user = User(username=username, password_hash=hashed, role=role)
            db.session.add(new_user)
            db.session.commit()
            
            log = AuditLog(user_id=new_user.id, action="User registered")
            db.session.add(log)
            db.session.commit()
            
            flash("Registration successful. Please login.", "success")
            return redirect(url_for('auth.login'))
            
    return render_template('register.html')

@auth_bp.route('/logout')
def logout():
    user_id = session.get('user_id')
    if user_id:
        log = AuditLog(user_id=user_id, action="User logout")
        db.session.add(log)
        db.session.commit()
        
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for('public.index'))

