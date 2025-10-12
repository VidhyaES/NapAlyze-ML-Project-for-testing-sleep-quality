from django.shortcuts import render
import joblib
import numpy as np
from django.http import HttpResponse

# Load model (assuming you saved sleep_model.pkl in project root)
model = joblib.load(r"c:\Users\msi vishnu\ML_IHUB\sleep_model.pkl")
#model = joblib.load(r"C:\Users\msi vishnu\Downloads\sleep_model.pkl")

def home(request):
    if request.method == "POST":
        sleep_duration = float(request.POST['sleep_duration'])
        activity = float(request.POST['activity'])
        stress = float(request.POST['stress'])
        bmi = float(request.POST['bmi'])
        heart_rate = float(request.POST['heart_rate'])
        steps = float(request.POST['steps'])
        age = float(request.POST['age'])
        gender = float(request.POST['gender'])  # 0=Male, 1=Female

        features = np.array([[sleep_duration, activity, stress, bmi,
                              heart_rate, steps, age, gender]])
        prediction = model.predict(features)[0]

        return render(request, "predictor/result.html", {"result": prediction})
    return render(request, "predictor/index.html",)
