from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Benchmark
from benchmark import run_benchmark
from flask import jsonify
import psutil


app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')
def home():
    return redirect(url_for('login'))


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        user = User(username=username, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect(url_for('login'))

    return render_template('register.html')


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))

    return render_template('login.html')


# DASHBOARD
@app.route('/dashboard')
@login_required
def dashboard():

    results = Benchmark.query.filter_by(
        user_id=current_user.id
    ).order_by(Benchmark.id.desc()).all()

    return render_template(
        'dashboard.html',
        username=current_user.username,
        results=results
    )


# RUN BENCHMARK
@app.route('/run_benchmark')
@login_required
def run_benchmark_route():

    cpu_name, single_score, multi_score, time_taken = run_benchmark()

    result = Benchmark(
        user_id=current_user.id,
        cpu_name=str(cpu_name),
        single_core_score=single_score,
        multi_core_score=multi_score,
        time_taken=time_taken
    )

    db.session.add(result)
    db.session.commit()

    return redirect(url_for('dashboard'))

@app.route('/cpu_info')
@login_required
def cpu_info():

    cpu_data = {
        "cores": psutil.cpu_count(logical=True),
        "physical_cores": psutil.cpu_count(logical=False),
        "frequency": psutil.cpu_freq().current,
        "usage": psutil.cpu_percent(interval=1)
    }

    return jsonify(cpu_data)



# LOGOUT
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
