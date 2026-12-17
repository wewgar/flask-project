from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/register')
def register():
    return render_template('register.html') # тех ком для stash

<<<<<<< HEAD
if __name__ == '__main__':
    app.run(debug=True)
=======
@app.route('/login')
def login():
    return render_template('login.html')


@app.route("/test")
def test():
  return "Test route"


if __name__ == "__main__":
  app.run(debug=True)
>>>>>>> feature-login-ui
