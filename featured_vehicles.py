import psycopg2
import json
from flask import Blueprint, render_template

featured_vehicles_blueprint = Blueprint('featured_vehicles', __name__)

# Database connection settings
DB_HOST = 'localhost'
DB_NAME = 'vehicles_db'
DB_USER = 'vehicles_user'
DB_PASSWORD = 'vehicles_password'

# Establish a database connection
def get_db_connection():
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    return conn

# Fetch featured vehicles data from the database
def get_featured_vehicles():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM featured_vehicles")
    featured_vehicles = cur.fetchall()
    conn.close()
    return featured_vehicles

# Render featured vehicles on the homepage
@featured_vehicles_blueprint.route('/homepage')
def render_featured_vehicles():
    featured_vehicles = get_featured_vehicles()
    return render_template('featured_vehicles.html', featured_vehicles=featured_vehicles)
