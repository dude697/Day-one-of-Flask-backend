from flask import Flask,redirect,url_for
app = Flask(__name__)
@app.route('/')
def home_page():
      return "home page"
@app.route('/pass')
def success():
      return "congretulation you pass the exam"
@app.route('/fail')
def loss():
      return 'Better luck next time'
#dynamic URL
@app.route('/success/<int:marks>')
def pass_or_fail(marks):
      if marks>50:
            return redirect(url_for('success'))
      else:
            return redirect(url_for('loss'))

if __name__ == "__main__":
      app.run(debug=True)
      app.run(debug=True)