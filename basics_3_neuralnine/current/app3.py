from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    elif request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        # Here you would typically validate the username and password
        if username == 'admin' and password == 'secret':
            return "Successfully logged in!"
        else:
            return "Invalid credentials, please try again."
        

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5557, debug=True)