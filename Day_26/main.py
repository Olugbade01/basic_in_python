from flask import Flask, render_template, request, redirect, url_for
import os 

app = Flask(__name__)

@app.route('/')
def home():
    techs = ['HTML', "CSS", "Flask", "Django", "Python"]
    name = "26th day of 30 Days of Python Programming"
    return render_template('home.html', techs=techs, name=name, title = 'Home')
#     return '<h1>This is the home page!</h1>'



@app.route('/about')
def about():
    name = "26th day of 30 Days of Python Programming"
    return render_template('about.html', name=name, title = 'About Us')
#     return '<h1>This page is about us</h1>'
@app.route('/result')
def result():
    return render_template('result.html')
@app.route('/post', methods=['GET', 'POST'])
def post():
    name = 'Text Analyzer'
    if request.method == 'GET':

        return render_template('post.html', name=name, title = name)

    if request.method == 'POST':
        content = request.form['content']
        print(content)
        return redirect(url_for('result'))
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 3000))
    app.run(debug=True, host='0.0.0.0', port=port)


