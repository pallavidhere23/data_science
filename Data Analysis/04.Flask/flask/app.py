
from flask import Flask
'''
 It creates an instance of the Flask class,
 which will be your WSGI (web server gateway interface) application
'''

## WSGI Application
app = Flask(__name__)    # Initialising/Instance of flask app

@app.route("/")          # Route of homepage
def welcome():
    return "Welcome to this best Flask course.This should be an amazing course"

if __name__=="__main__":  ## Entry point of any .py filr 
    app.run(debug=True)

