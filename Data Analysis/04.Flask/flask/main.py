from flask import Flask, render_template
'''
 It creates an instance of the Flask class,
 which will be your WSGI (web server gateway interface) application
'''

## WSGI Application
app = Flask(__name__)    # Initialising/Instance of flask app

@app.route("/")          # Route of homepage
def welcome():
    return "<HTML><H1>Welcome to this Flask course.</H1></HTML>"


@app.route("/index")          # Route 
def index():
    return render_template('index.html')


@app.route("/about")          # Route
def about():
    return render_template('about.html')

if __name__=="__main__":  ## Entry point of any .py filr 
    app.run(debug=True)
