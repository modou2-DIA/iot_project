from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user
import json
import random 
from app import db
from datetime import datetime

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/test')
def test():
    return render_template('test.html', name="Monsieur DIA")

@dashboard_bp.route('/') 
def index():
     #return render_template('dashboard/test.html', name="Monsieur DIA")
     return render_template('dashboard/index.html') 
   

@dashboard_bp.route('/dashboard')
@login_required
def accueil():
     
     return render_template('dashboard/dashboard.html') 

@dashboard_bp.route('/api/data')
def get_data():
    # Simule les données ; à remplacer par la lecture réelle (JSON, DB, etc.)
    data = {
        "labels": ["Température", "Humidité"],
        "values": [random.uniform(20, 30), random.uniform(40, 60)]
    }
    return jsonify(data) 

@dashboard_bp.route('/history')
@login_required
def history():
     
     return render_template('dashboard/history.html') 

@dashboard_bp.route('/manage_users')
@login_required
def manage_users():
     
     return render_template('dashboard/manage_users.html') 


@dashboard_bp.route('/export_csv')
def export_csv():
    import csv
    from flask import Response

    # Exemple de records, à remplacer par tes vrais records
    records = [
        {'timestamp': '01/06/2025 09:00', 'temperature': 25.4, 'humidity': 45},
        {'timestamp': '01/06/2025 10:00', 'temperature': 26.1, 'humidity': 43},
        {'timestamp': '01/06/2025 11:00', 'temperature': 25.8, 'humidity': 44},
    ]

    def generate():
        data = csv.writer([])
        yield 'Date,Température (°C),Humidité (%)\n'
        for r in records:
            yield f"{r['timestamp']},{r['temperature']},{r['humidity']}\n"

    return Response(generate(), mimetype='text/csv',
                    headers={"Content-Disposition": "attachment;filename=historique.csv"})


@dashboard_bp.route('/api/history')
def api_history():
    start_date = request.args.get('start')
    end_date = request.args.get('end')

    # Exemple statique pour tester — ensuite tu peux utiliser un filtre SQL par timestamp
    records = [
        {'timestamp': '01/06/2025 09:00', 'temperature': 25.4, 'humidity': 45},
        {'timestamp': '01/06/2025 10:00', 'temperature': 26.1, 'humidity': 43},
    ]

    return jsonify({'records': records})
