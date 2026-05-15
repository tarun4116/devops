from flask import Flask, render_template, request, redirect

app = Flask(__name__)

expenses = []

@app.route('/')
def home():
    return render_template('index.html', expenses=expenses)

@app.route('/add', methods=['POST'])
def add_expense():
    person = request.form['person']
    amount = request.form['amount']
    description = request.form['description']

    expenses.append({
        'person': person,
        'amount': amount,
        'description': description
    })

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)