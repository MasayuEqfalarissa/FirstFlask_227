from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    nama = ''
    pesan = ''
    if request.method == 'POST':
        nama = request.form['nama']
        pesan = request.form['pesan']
    return render_template('index.html', nama=nama, pesan=pesan)

if __name__ == '__main__':
    app.run(debug=True)
