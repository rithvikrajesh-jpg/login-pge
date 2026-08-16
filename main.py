from flask import Flask, render_template, request, url_for,redirect 
import mysql.connector 
import re

# initialize the Flask application
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=['GET', 'POST'])
def register():
    msg = ''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form and 'email' in request.form:
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        mydb = mysql.connector.connect(
            host='remotemyql.com',
            user='Rz8hqnldk4',
            password='nd0wk03xeo',
            database='Rz8hqnldk4'
        )
        mycursor = mydb.cursor()
        print(username)
        mycursor.execute("SELECT * FROM loginDetails WHERE Name = %s AND email_id = %s", (username, email))
        account = mycursor.fetchone()
        if account:
            msg = 'Account already exists!'
        elif not re.match(r'[^@]+@[^@]+\.[^@]+', email):
            msg = 'Invalid email address!'
        elif not re.match(r'^[A-Za-z0-9]+$', username):
            msg = 'Username must contain only characters and numbers!'
        elif not username or not password or not email:
            msg = 'Kindly fill the details!'
        else:
            mycursor.execute("INSERT INTO loginDetails VALUES (NULL, %s, %s, %s)", (username, password, email))
            mydb.commit()
            msg = 'Registration is Successful!'
            name = username
            return render_template('dasboard.html', msg=msg, name=name)
    elif request.method == 'POST':
        msg = "Kindly fill the details!"
    return render_template('register.html', msg=msg)

@app.route('/login', methods=['GET', 'POST'])
def login():
    msg=''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
     username = request.form['username']
     password = request.form['password']
     mydb = mysql.connector.connect(
         host = 'remotemyql.com',
         user = 'Rz8hqnldk4',
         password = 'nd0wk03xeo',
         database = 'Rz8hqnldk4'
     )
     mycursor = mydb.cursor()
     mycursor.execute("SELECT * FROM loginDetails WHERE Name = %s AND password = %s", (username, password))
     account = mycursor.fetchone()
     if account:
         print("login success")
         name = account[1]
         id = account [0]
         msg = 'logged in sucessfully'
         print ('login successful')
         return render_template("index.html", msg=msg, name=name, id=id)
     else:
         msg = 'incorrect Credentials. please check'
         return render_template("login.html", msg=msg)
    else:
        return render_template("login.html")   


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/logout")
def logout():
    name = ""
    id = ""
    msg = "logged out succesfully"
    return render_template("login.html", msg=msg, name=name, id=id)

if __name__ == '__main__':
    app.run(debug=True)    