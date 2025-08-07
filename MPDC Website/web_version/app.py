from flask import Flask, render_template
from flask import send_file, Response
from flask import send_file

import pandas as pd
import sqlite3
import os
conn = sqlite3.connect('database.db')
print("📍 Database location:", os.path.abspath('database.db'))

app = Flask(__name__)

@app.route('/')
def dashboard():
    user = {'name': 'Guest', 'role': 'staff'}
    return render_template('dashboard.html', user=user)

@app.route('/zoning')
def zoning():
    return render_template('zoning.html')
    
@app.route('/land_titles')
def land_titles():
    return render_template('land_title.html')
    
@app.route('/development_fund')
def export_development_fund():  # ✅ Make sure this name is unique
    file_path = 'static/excel/development_fund.xlsx'
    df = pd.read_excel(file_path)
    fund_data = df.to_dict(orient='records')
    return render_template('development_fund_excel.html', fund_data=fund_data)
    
    
if __name__ == '__main__':
    app.run(debug=True)