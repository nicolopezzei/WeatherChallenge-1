from turtle import color

from flask import Flask,render_template,url_for
from datetime import date
from random import Random,randint 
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
    today = date.today()
    reference = date(today.year,today.month,1)
    weekday = reference.weekday()
    calendar = []
    points=[]
    list_color=[]
    b = 1
    
    
    if today.month in [1,3,5,7,8,10,12]:
        month_length = 31
    elif today.month == 2:
        month_length = 28
    else:
        month_length = 30
    
    for a in range(weekday):
        calendar.append("")
   
    while b <= month_length:
        day_point=(randint(50, 95))
        if day_point<75:
            point_color="red"

        elif day_point<85:
            point_color="orange"
        else:
            point_color="green"

        points.append(day_point)
        list_color.append(point_color)
        calendar.append(b)
        b+=1
        
        
    while len(calendar)<=35:
        calendar.append("")

    result = [date_result,calendar,points,list_color]


    return render_template("dashboard.html", data=result)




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