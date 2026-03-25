import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration (SQLite)
# This creates a file named 'database.db' in the same folder
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model (Matches your Project/Client logic)
class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), default="Open")
    comments = db.Column(db.Text)
    start_date = db.Column(db.String(20))
    end_date = db.Column(db.String(20))

# --- ROUTES ---

@app.route('/')
def home():
    # Fetch all records to show in the table (Screenshot 2)
    all_projects = Project.query.all()
    return render_template('home.html', projects=all_projects)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        # Get data from form (Screenshot 1)
        new_project = Project(
            name=request.form.get('name'),
            status=request.form.get('status'),
            comments=request.form.get('comments'),
            start_date=request.form.get('start_date'),
            end_date=request.form.get('end_date')
        )
        db.session.add(new_project)
        db.session.commit()
        return redirect(url_for('home'))
    
    return render_template('create.html')

# This part ensures the database is created the moment you run app.py
if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True)