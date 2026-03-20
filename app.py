from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/beginners')
def beginners():
    return render_template('beginners.html')

@app.route('/dolores')
def dolores():
    return render_template('dolores.html')

@app.route('/astral')
def astral():
    return render_template('astral.html')

if __name__ == '__main__':
    app.run(debug=True)