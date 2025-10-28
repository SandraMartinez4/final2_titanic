from django.shortcuts import render
import os, joblib, numpy as np
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'titanic_model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'scaler.pkl')
try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
except Exception:
    model = None
    scaler = None
def input_view(request):
    return render(request, 'predictor/form.html')
def result_view(request):
    error = None
    probability = None
    prediction = None
    if request.method == 'POST':
        try:
            pclass = int(request.POST.get('pclass'))
            sex = int(request.POST.get('sex'))
            age = float(request.POST.get('age'))
            fare = float(request.POST.get('fare'))
        except Exception:
            error = 'Introduce valores válidos para todos los campos.'
            return render(request, 'predictor/result.html', {'error': error})
        if model is None or scaler is None:
            error = 'Modelo no disponible.'
            return render(request, 'predictor/result.html', {'error': error})
        X = np.array([[pclass, sex, age, fare]], dtype=float)
        Xs = scaler.transform(X)
        prob = model.predict_proba(Xs)[0][1]
        probability = round(float(prob)*100,2)
        prediction = 'Sobrevivir' if prob >= 0.5 else 'No sobrevivir'
    return render(request, 'predictor/result.html', {'probability': probability, 'prediction': prediction, 'error': error})
