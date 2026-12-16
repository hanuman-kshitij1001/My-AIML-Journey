# =====================================================
# QUERY PARAMETER
# =====================================================
# Query parameter URL mein "?" ke baad likhe jaate hain.
# Ye data ko filter, sort, search ya limit karne ke kaam aate hain.
#
# Format:
# /items?skip=0&limit=10
# ? se shuru hota hai, key=value ki form mein, aur
# ek se zyada hone par & se alag karte hain.
#
# FastAPI mein kaise pehchana jata hai?
# Jo function argument URL path mein {} ke andar nahi hai,
# wo automatically query parameter ban jata hai.
#
# Default value:
# Agar default value diya hai (jaise limit: int = 10),
# to parameter optional hota hai.
# Agar default nahi diya, to required hota hai.
#
# Optional banane ke liye default None dete hain.
#
# Type hint se value automatically convert aur validate hoti hai.
# Galat type aane par 422 error aata hai.
#
# Validation ke liye Query() use hota hai (fastapi se import):
# gt, ge, lt, le           -> number limits
# min_length, max_length   -> string length
# pattern                  -> regex match
#
# Path vs Query parameter:
# Path parameter  -> KAUNSA resource (/users/5), hamesha required
# Query parameter -> filter/search/sort (/users?age=20), aksar optional
#
# Common use:
# Pagination (skip, limit), searching (q), filtering (city, age), sorting
#
# Common mistakes:
# 1. Required parameter ke baad default wala likhna bhoolna nahi,
#    balki default wale ko pehle likh dena (Python error deta hai).
# 2. Query() import karna bhool jana.



from fastapi import FastAPI, HTTPException, Path, Query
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


@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="Sort on the basis of height, weight or age", examples=["name", "age"]), order: str = Query("asc", description="Order of sorting is Descending", examples=["asc", "desc"])):
    # data = load_data()
    # return sorted(data, key=lambda x: x.get(sort_by, ""), reverse=(order == "desc"))
    valid_sort_fields = ["name", "age", "height", "weight"]
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Must be one of {valid_sort_fields}")

    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order.Selction Must be in'asc' or 'desc'")

    data = load_data()
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, ""), reverse=(order == "desc"))