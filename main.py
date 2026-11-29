from flask import Flask, render_template, request, jsonify
import webbrowser
from threading import Timer, Thread

app = Flask(__name__)


# Afficher l'interface
@app.route("/")
def accueil():
    return render_template("index.html")


# Recevoir les options sélectionnées
@app.route("/lancer", methods=["POST"])
def lancer():
    options = request.get_json()

    # Lancer l'automatisation en arrière-plan
    Thread(
        target=executer_taches,
        args=(options,),
        daemon=True
    ).start()

    return jsonify({"status": "success", "message": "Automatisation lancée"})


def executer_taches(options):

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.support.ui import Select
    from selenium.webdriver.support.relative_locator import locate_with
    import time
    import re

    if options["navig"]=="chrome":
        driver = webdriver.Chrome()
    if options["navig"]=="edge":
        driver = webdriver.Edge()
    if options["navig"]=="firefox":
        driver = webdriver.Firefox()

    from automation import StartZoo,FoodTask,ShopTask,SpyTask,ExploTask,PanelTask,EggTask,EndZoo,Intendance

    StartZoo(driver, options["pseudo"],options["password"])

    if "foodbox" in options["tasklist"]:
        FoodTask(driver, options["sante"])

    if "shopbox" in options["tasklist"]:
        ShopTask(driver)

    if "spybox" in options["tasklist"]:
        SpyTask(driver)

    if "explobox" in options["tasklist"]:
        ExploTask(driver)

    if "panelbox" in options["tasklist"]:
        PanelTask(driver)

    EggTask(driver, options["noeuf1"],options["noeuf2"],options["noeuf3"],options["noeuf4"])

    Intendance(driver)

    EndZoo(driver)
    

if __name__ == "__main__":
    # Ouvrir le navigateur après le démarrage de Flask
    Timer(1.5, lambda: webbrowser.open("http://127.0.0.1:5000")).start()

    app.run(debug=False, use_reloader=False)