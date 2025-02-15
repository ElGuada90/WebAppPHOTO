from flask import Flask, render_template
from webapp import app
from datetime import datetime

@app.route('/')
@app.route('/home')
def home():
    now = datetime.now()
    formatted_now = now.strftime("%A, %d %B, %Y at %I:%M:%S %p")
    return render_template(
        "photo.html",
        title = "EG90  Photo",
        message = "Top Stream ",
        content =  formatted_now)  