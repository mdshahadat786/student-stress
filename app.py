from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl","rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    age = float(request.form['age'])
    study = float(request.form['study'])
    sleep = float(request.form['sleep'])
    social = float(request.form['social'])
    pressure = float(request.form['pressure'])
    exam = float(request.form['exam'])
    support = float(request.form['support'])

    data = np.array([[age,study,sleep,social,pressure,exam,support]])

    prediction = model.predict(data)

    suggestions = []

    if sleep < 6:
        suggestions.append("Take at least 7-8 hours sleep")

    if study > 6:
        suggestions.append("Take short breaks during study")

    if social > 4:
        suggestions.append("Reduce social media usage")

    if pressure > 4:
        suggestions.append("Try meditation or relaxation")

    if prediction == 1:
        result = "Student is Stressed"
    else:
        result = "Student is Not Stressed"

    return render_template("index.html", prediction_text=result, tips=suggestions)

if __name__ == "__main__":
    app.run(debug=True)