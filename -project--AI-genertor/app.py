import json
from flask import Flask, render_template, request, jsonify, redirect, url_for
from config import Config
from models import db, Project, Template, Sensor, User
from utils.ai_generator import generate_multiple_projects, generate_project_code
from utils.zip_exporter import download_zip
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Create database tables
with app.app_context():
    db.create_all()

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('admin_dashboard'))
        return render_template('login.html', error='Invalid username or password')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/')
def index():
    templates = Template.query.all()
    return render_template('index.html', templates=templates)

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        domain = data.get('domain', 'IoT')
        budget = data.get('budget', 5000)
        skill = data.get('skill', 'Beginner')
        college = data.get('college', 'Engineering')
        
        # Generate 5 project ideas via OpenAI
        projects_data = generate_multiple_projects(domain, budget, skill, college)
        
        if not projects_data:
            return jsonify({'error': 'No projects generated from AI.'}), 500

        saved_projects = []
        for p in projects_data:
            project = Project(
                name=p.get('title', 'Untitled Project'),
                description=p.get('description', ''),
                domain=domain,
                budget=budget,
                skill_level=skill,
                college=college,
                sensors_used=", ".join(p.get('sensors', [])),
                files_json=json.dumps(p)
            )
            db.session.add(project)
            saved_projects.append(project)
        
        db.session.commit()
        
        return jsonify({
            'message': '5 Projects generated successfully!',
            'projects': [p.to_dict() for p in saved_projects]
        })
    except Exception as e:
        db.session.rollback()
        print(f"CRITICAL ERROR in /generate: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/sensors')
def sensor_catalog():
    query = request.args.get('query', '')
    category = request.args.get('category', '')
    
    sensors_query = Sensor.query
    if query:
        sensors_query = sensors_query.filter(Sensor.name.contains(query) | Sensor.model.contains(query))
    if category:
        sensors_query = sensors_query.filter(Sensor.category == category)
        
    sensors = sensors_query.all()
    categories = db.session.query(Sensor.category).distinct().all()
    categories = [c[0] for c in categories]
    
    return render_template('sensors.html', sensors=sensors, categories=categories)

@app.route('/project/<int:project_id>')
def project_details(project_id):
    project = Project.query.get_or_404(project_id)
    # If the project doesn't have "files" yet (only ideas), we might need to generate code
    # But for now, let's assume the ideas are enough for the preview
    return render_template('preview.html', project=project.to_dict())

@app.route('/generate_code/<int:project_id>')
def generate_full_code(project_id):
    project = Project.query.get_or_404(project_id)
    # Check if files_json already looks like actual files or just idea data
    data = json.loads(project.files_json)
    if "app.py" not in data:
        # Generate full code
        files = generate_project_code(project.description, project.domain)
        project.files_json = json.dumps(files)
        db.session.commit()
    return jsonify({'message': 'Code generated!', 'files': json.loads(project.files_json)})

@app.route('/history')
def history():
    projects = Project.query.order_by(Project.created_at.desc()).all()
    return render_template('history.html', projects=projects)

@app.route('/download/<int:project_id>')
def download(project_id):
    project = Project.query.get_or_404(project_id)
    data = json.loads(project.files_json)
    if "app.py" not in data:
        # Fallback if code wasn't generated yet
        files = generate_project_code(project.description, project.domain)
    else:
        files = data
    return download_zip(project.name, files)

@app.route('/admin')
@login_required
def admin_dashboard():
    project_count = Project.query.count()
    sensor_count = Sensor.query.count()
    latest_projects = Project.query.order_by(Project.created_at.desc()).limit(5).all()
    return render_template('admin/dashboard.html', project_count=project_count, sensor_count=sensor_count, projects=latest_projects)

@app.route('/admin/sensors', methods=['GET', 'POST'])
@login_required
def admin_sensors():
    if request.method == 'POST':
        # Add new sensor
        name = request.form.get('name')
        model = request.form.get('model')
        category = request.form.get('category')
        price = request.form.get('price', type=int)
        voltage = request.form.get('voltage')
        interface = request.form.get('interface')
        datasheet = request.form.get('datasheet')
        
        new_sensor = Sensor(name=name, model=model, category=category, price_inr=price, 
                           voltage=voltage, interface=interface, datasheet_url=datasheet)
        db.session.add(new_sensor)
        db.session.commit()
        return redirect(url_for('admin_sensors'))
        
    sensors = Sensor.query.all()
    return render_template('admin/sensors.html', sensors=sensors)

@app.route('/admin/sensors/delete/<int:id>', methods=['POST'])
@login_required
def delete_sensor(id):
    sensor = Sensor.query.get_or_404(id)
    db.session.delete(sensor)
    db.session.commit()
    return redirect(url_for('admin_sensors'))

@app.route('/admin/projects/delete/<int:id>', methods=['POST'])
@login_required
def delete_project(id):
    project = Project.query.get_or_404(id)
    db.session.delete(project)
    db.session.commit()
    return redirect(url_for('history'))

if __name__ == '__main__':
    app.run(debug=True)
