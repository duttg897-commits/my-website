from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/google8dc1ec71a0e9b291.html')
def google_verify():
    return send_from_directory('.', 'google8dc1ec71a0e9b291.html')

if __name__ == '__main__':
    app.run(debug=True)