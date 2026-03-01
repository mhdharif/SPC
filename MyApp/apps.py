from django.apps import AppConfig


class MyappConfig(AppConfig):
    name = 'MyApp'

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def parent_home():
    return render_template('Parent/parentnew.html')  # This is the main page that will be shown

if __name__ == '__main__':
    app.run(debug=True)
