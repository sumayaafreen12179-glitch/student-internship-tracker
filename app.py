from flask import Flask, render_template, request

app = Flask(__name__)

applications = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        company = request.form['company'].title()
        role = request.form['role']
        status = request.form['status']
        date = request.form['date']
        applications.append({
            'company': company,
            'role': role,
            'status': status,
            'date': date
        })
    return render_template('index.html', applications=applications)

if __name__ == '__main__':
    app.run(debug=True)