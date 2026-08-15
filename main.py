from flask import Flask, render_template

# initialize the Flask application
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route('/login', method=['GET', 'POST'])
def login():
    msg=''
    if request.method == 'POST' and 'username' in reguest.form and 'password' in request.form:
     username = request.form['username']
     password = request.form['password']
     mydb = mysql.connector.connect(
         host = 'remotemyql.com',
         user = 'Rz8hqnldk4',
         password = 'nd0wk03xeo',
         database = 'Rz8hqnldk4'
     )
     mycursor = mydb.cursor()
     mycursor.excute("SELECT", "FROM loginDetails WHERE Name = %s AND password =%s",password)
     account = mycursor.fetchhone()
     if account:
         print("login success")
         name = account[1]
         id = account [0]
         msg = 'logged in sucessfully'
         print ('login successful')
         return render_template("index.html", msg=msg, name=name, id=id)
     else:
         msg = 'incorrect Credentials. please check'
         return render_template("login html", msg=msg)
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