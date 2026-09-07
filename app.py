from flask import Flask, render_template, request
from joblib import load

app = Flask(__name__)

# load model file
model = load('floods.save')
sc = load('transform.save')

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/predict')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    cloud_cover = float(request.form['cloud_cover'])
    annual_rainfall = float(request.form['annual_rainfall'])
    jan_feb = float(request.form['jan_feb'])
    mar_may = float(request.form['mar_may'])
    jun_sep = float(request.form['jun_sep'])

    import numpy as np
    input_data = np.array([[cloud_cover, annual_rainfall, jan_feb, mar_may, jun_sep]])
    input_data = sc.transform(input_data)
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        return render_template('chance.html')
    else:
        return render_template('no_chance.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)