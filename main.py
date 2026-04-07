import flask as f
import time

app = f.Flask(__name__)

time.sleep(99999999999999999999999999999999999999999999999999999999999999999999999999)

@app.route('/')
def index():
    return f.render_template("index.html")

@app.route('/help')
def help():
    return "Hii, helloo."

app.run()