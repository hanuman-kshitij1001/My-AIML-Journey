from fastapi import FastAPI, HTTPException
import json

app = FastAPI()

# Apko sabse pahel json se data ko load karne ke liye ek function likhna pade
def load_data():
        with open("patients.json", "r") as file:
            data = json.load(file)
        return data

@app.get("/view")
def view_patients():
    # Yaha pe haam view aur jitna bhi data hamre pass hai haam usse pane client ko bhejdnge

    

    data = load_data()
    return data

@app.get("/patients/{patient_id}")
def get_patient(patient_id: str):
    # yaha pe haam pura data late hai aaur fir usme se patient_id ke hisab se patient ko filter karenge
    data = load_data()

    # ab haam patient ko filter karenge jisme patient_id match karega
    #patient = next((p for p in data if p["id"] == patient_id), None)  # Python dictionary par directly iterate karne par keys return karta hai, values nahi.
    patient = data.get(patient_id)

    # nahi mila to 404 error return karenge
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


