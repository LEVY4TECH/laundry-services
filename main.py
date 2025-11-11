import os

from flask import Flask, render_template, redirect, url_for, session, flash, jsonify,request

from database import fetch_admin, fetch_users, insert_admin, insert_users, check_admin

from datetime import datetime

from flask_bcrypt import Bcrypt

app = Flask(__name__)

bcrypt = Bcrypt(app)

app.secret_key = os.environ.get("SECRET_KEY", "dev_secret")


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/bookings')
def bookings():
    bookings = fetch_users()
    return render_template('bookings.html')

@app.route('/add_bookings', methods = ['GET', 'POST'])
def add_booking():
    if request.method == 'POST':
        full_name = request.form['name']
        phone_number = request.form['phone']
        email = request.form['email']
        pickup_location = request.form['location']
        pickup_time = request.form['time']
        additional_information = request.form['message']
        new_bookings = (full_name, phone_number, email, pickup_location, pickup_time, additional_information)
        insert_users(new_bookings)
        flash("Bookings added succesfully.", "success")
        return redirect(url_for('bookings'))

@app.route('/register', methods = ['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        user = check_admin(email)

        if not user:
            new_user = (full_name, email, hashed_password)
            insert_admin(new_user)
            flash("Registration succesfull.", "success")

            return redirect(url_for('login'))

        else:
            flash("You are already registered, please log in", "info")
            return redirect(url_for('login'))
    
    return render_template('aregister.html')


@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = check_admin(email)

        if not user:
            flash("Please register first!", "warning")
            return redirect(url_for('register'))
        else:
            if bcrypt.check_password_hash(user[3], password):
                flash("Logged succesfully", "success")
                return redirect(url_for('admin_dashboard'))
            else:
                flash("Wrong password, please try again", "warning")
                return redirect(url_for('login'))

    return render_template('alogin.html')

@app.route('/admin_dashboard')
def admin_dashboard():
    # Check if admin is logged in
    # if 'admin_id' not in session:
    #     flash('Please log in first')
    #     return redirect(url_for('login'))

    bookings = fetch_users()
    return render_template('admin.html', bookings=bookings)

@app.route('/admin_logout')
def admin_logout():
    session.pop('admin_id', None)
    flash('Logged out successfully')
    return redirect(url_for('home'))






# if __name__ == '__main__':
#     port = int(os.environ.get("PORT", 5000))
#     app.run(host='0.0.0.0', port=port)

app.run(debug=True)