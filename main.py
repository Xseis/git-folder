import flask as f

app = f.Flask(__name__)



@app.route('/')
def index():
    return f.render_template("index.html")

@app.route('/help')
def help():
    return "Hii, helloo."

app.run()