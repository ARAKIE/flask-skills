from flask import Flask, render_template
import pyodbc

app = Flask(__name__)

def get_db_connection():
    conn = pyodbc.connect(
        "Driver={ODBC Driver 17 for SQL Server};"
        "Server=LAPTOP-D08RE6TH\\SQLEXPRESS01;"  # غيره لاسم السيرفر عندك
        "Database=portfolio_db;"                 # اسم قاعدة البيانات
        "Trusted_Connection=yes;"               # يعني يستخدم Windows Authentication
    )
    return conn


@app.route("/")
def homepage():
    return render_template("homepage.html", pagetitle="Home Page")

@app.route("/about")
def about():
    return render_template("about.html", pagetitle="About")

@app.route("/skills")
def skills():
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("SELECT name, level FROM skills")
    data = cursor.fetchall()

    skills_list = [{"name": row[0], "level": row[1]} for row in data]

    cursor.close()
    db.close()

    return render_template("skills.html", pagetitle="Skills", skills=skills_list, custom_css="skills")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
