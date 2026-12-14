
from fastapi import FastAPI, HTTPException, Path
import json

app = FastAPI()

def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data

@app.get("/view")
def view_patients():
    data = load_data()
    return data

@app.get("/patients/{patient_id}")
def get_patient(patient_id: str = Path(..., description="ID of the patient in the DB", examples=["P001"])):
    data = load_data()

    patient = data.get(patient_id)

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    return patient



# =====================================================
# HTTPException
# =====================================================
# HTTPException FastAPI ka ek class hai jisse hum jaan-boojhkar
# error response (jaise 404, 400) client ko bhejte hain.
# fastapi se import hota hai: from fastapi import HTTPException
#
# Kab use karte hain?
# Jab request mein koi problem ho. Jaise user ID database mein
# nahi mili (404), ya galat data aaya (400).
#
# Kaise use karte hain?
# raise karte hain (return nahi):
# raise HTTPException(status_code=404, detail="User not found")
#
# Do main arguments:
# status_code -> error ka HTTP code (404, 400, 401, 403 etc.)
# detail      -> error ka message (client ko dikhta hai)
#
# Response ka format:
# {"detail": "User not found"}
#
# Common status codes:
# 400 -> Bad Request (galat request)
# 401 -> Unauthorized (login nahi hai)
# 403 -> Forbidden (permission nahi hai)
# 404 -> Not Found (resource nahi mila)
#
# Important points:
# 1. return nahi, raise karna hai. raise karte hi function wahin ruk jata hai.
# 2. detail mein string ke alawa dict ya list bhi de sakte ho.
# 3. headers argument se custom headers bhi bhej sakte ho (optional).
