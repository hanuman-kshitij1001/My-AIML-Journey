from fastapi import FastAPI
import json
app = FastAPI()

@app.get("/")
def hello():    
        return {"message": "Patient Management System API is running successfully!"}

@app.get("/about")
def about():
    return {"message": "A fully functional API to manage patient records."}

# Yaha se haam apan kaam Suru karenge we are making end point

# yaha pe haam view aur jitna bhi data hamre pass hai haam usse pane client ko bhejdnge

# Apko sabse pahel json se data ko load karne ke liye ek function likhna pade
def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data


@app.get("/view")

def view_patients():
     data = load_data()
     return data