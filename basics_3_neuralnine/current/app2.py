from flask import Flask, render_template

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/')
def index():
    myList = [1, 2, 3, 4, 5]
    myString = "This is my string"
    return render_template('index.html', myList=myList, myString=myString)

@app.route('/other/<name>')
def other(name):
    username = name
    stuff = 'This is bold stuff'
    pizza = ['pepperoni', 'mushroom', 'pineapple']
    return render_template('other.html', 
                           username=username,
                           stuff=stuff,
                           pizza=pizza)

@app.template_filter('reverse_string')
def reverse_string(s):
    return s[::-1]

@app.template_filter('alternate_case')
def alternate_case(s):
    return ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s))

# Custom error pages 
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def page_not_found(e):
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5556,debug=True)
