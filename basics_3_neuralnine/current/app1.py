from flask import Flask,request, make_response

app = Flask(__name__)

@app.route('/', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        return "<h1>Received a POST request!</h1>",200
    else:
        return "<h1>Received a GET request!</h1>",201

@app.route('/home/<name>')
def home(name):
    return f"<h2>Welcome, {name}!</h2>"


@app.route('/add/<int:number1>/<int:number2>')
def add(number1, number2):
    result = number1 + number2
    return f"<h3>Adding {number1} and {number2} gives: {result}</h3>"


@app.route('/handle_req')
def handle_req():
    if 'name' in request.args.keys() and 'age' in request.args.keys():
        name = request.args['name']
        age = request.args['age']
        return f"Hello {name}, you are {age} years old!"
    else:
        return "Please provide both name and age in the query parameters."

@app.route('/set_response', methods=['POST'])
def set_response():
    response = make_response('This is a custome response')
    response.headers['Custom-Header'] = 'This is my custom header'
    response.status_code = 202
    response.mimetype = 'text/plain'
    return response


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)