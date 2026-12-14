# sabse pahele yaah pe Haam fast API Se FastAPI import karenge
from click import command
from fastapi import FastAPI

# Since haam bass ek hello Word api bana rahe hai to haam ek FastAPI class ka object banaenge
# yaha kya honga ki haam bass ek chota kaam karenge jisko koi hit karega usse Hello Word Dikhai denga bass etna kaam hai 

app = FastAPI()

# Yaha pe Apna End Define katre hai 
@app.get("/")  # Ye Ek Root hai jo hamne define kiya hai yaha pe 
# #Yaha pe Haam apna rout define karte hai ess box ke andhr

# Eska Matlb hai ki hamre website.slash koi ess likhaga toh bass wo Hello word dekh paega bass 

# Ab Haam Ess End Point Ke Liye ek function bhi banyenge Uska name Rakhnge Hello 
def hello():
    return {"message": "Hello World"}  # Ye Haamne ek dictionary return ki hai jisme message key hai aur uska value Hello Word hai


# Run kaise karna hai 
# terminal me ye likhna hai apko = uvicon 02_code:app --reload
# Behind the scene ek unicorn server run ho jayega waha pe apka code api hit hit karne se dikh jayega 

# Ek tarika aur hai 
# fastapi dev main.py # esse hame wo purna wala me

# 1. Uvicorn command
#uvicorn	ASGI server jo FastAPI app run karta hai
#main	    Python file main.py ka naam (without .py)
#app	    main.py ke andar FastAPI instance ka variable
#--reload	Code change hone par server automatically restart hota hai

# 2. FastAPI CLI command
# fastapi dev main.py
# fastapi	FastAPI ka command-line interface
# dev	Development mode mein application run karta hai
# main.py	Python application file

#FastAPI CLI internally Uvicorn server ka use karta hai.