from flask import Flask,render_template,url_for
from datetime import date
app = Flask(__name__)

@app.route("/")
def homepage():
    return render_template("index.html")




@app.route("/dashboard")
def dashboard():


    # =====================MESE E ANNO TABELLA DASHBOARD========================
    today = date.today()
    mesi = {
        1: "gennaio", 2: "febbraio", 3: "marzo", 4: "aprile",
        5: "maggio", 6: "giugno", 7: "luglio", 8: "agosto",
        9: "settembre", 10: "ottobre", 11: "novembre", 12: "dicembre"
    }
    date_result = f"{mesi[today.month]} {today.year}"


    #=====================CALENDARIO TABELLA===================================
    weekday = today.weekday()








    return render_template("dashboard.html", data=date_result)




@app.route("/history")
def history():
    return render_template("history.html")

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/insertforecast")
def insertforecast():
    return render_template("insert-forecast.html")

@app.route("/loginerrore")
def loginerrore():
    return render_template("login-errore.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/publicforecasts")
def publicforecasts():
    return render_template("public-forecasts.html")

@app.route("/ranking")
def ranking():
    return render_template("ranking.html")

@app.route("/resources")
def resources():
    return render_template("resources.html")

@app.route("/weathersources")
def weathersources():
    return render_template("weather-sources.html")

if __name__ == "__main__":
    app.run(debug=True)