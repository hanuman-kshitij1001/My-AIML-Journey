# =====================================================
# 1. PATH PARAMETER (FastAPI)
# =====================================================
# Path parameter URL ka hi ek hissa hota hai, jisse hum kisi
# specific resource ko identify karte hain (jaise ek particular user).
# Ye URL mein {curly braces} ke andar likha jata hai.

# Example URL: /users/42  ->  yahan 42 path parameter hai.

from fastapi import FastAPI, Path

app = FastAPI()


# -----------------------------------------------------
# Basic syntax
# -----------------------------------------------------
# - URL mein {user_id} aur function ke argument ka naam same hona chahiye.
# - ": int" type hint se FastAPI value ko automatically int mein
#   convert aur validate karta hai.
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

# Output:
# GET /users/42   ->  {"user_id": 42}   (status 200)
# GET /users/abc  ->  422 Unprocessable Entity (abc int nahi hai)


# -----------------------------------------------------
# Path() se validation
# -----------------------------------------------------
# ge = greater than or equal, gt = greater than
# le = less than or equal,    lt = less than
# ... (Ellipsis) ka matlab: ye parameter required hai
@app.get("/items/{item_id}")
def get_item(item_id: int = Path(..., ge=1, description="Item ka ID")):
    return {"item_id": item_id}


# -----------------------------------------------------
# Multiple path parameters
# -----------------------------------------------------
@app.get("/users/{user_id}/orders/{order_id}")
def get_order(user_id: int, order_id: int):
    return {"user_id": user_id, "order_id": order_id}

# GET /users/5/orders/101 -> {"user_id": 5, "order_id": 101}


# -----------------------------------------------------
# Important points
# -----------------------------------------------------
# 1. Path parameter hamesha required hota hai, iska default value nahi hota.
# 2. Type hint nahi doge to value str maani jayegi.
# 3. Path parameter ek resource ko pehchanne ke liye hota hai;
#    filtering/searching ke liye query parameter use hota hai.
# 4. Agar value mein slash aa sakta hai (jaise file path), to
#    {file_path:path} likhna padta hai.


# -----------------------------------------------------
# Common mistakes
# -----------------------------------------------------
# 1. URL ke {naam} aur function ke argument ke naam mein mismatch
#    ({user_id} vs id). Tab FastAPI use query parameter maan leta hai.
# 2. Fixed route ko dynamic route ke BAAD likhna. Jaise /users/me ko
#    /users/{user_id} ke neeche likha to "me" bhi user_id ban jayega.
#    Fixed route hamesha pehle likho.
# 3. Type hint lagana bhool jana, jisse number bhi string ban jata hai.

# =====================================================
# PATH PARAMETER KAHAN KAHAN USE HOTA HAI (THEORY)
# =====================================================
# Path parameter tab use hota hai jab URL se hi ye pata chalna chahiye
# ki hume KAUNSA specific resource chahiye (kisi ek user, product,
# order ya post ko pehchanna ho).
#
# 1. Ek record ki details padhna (GET)
#    Jaise ek particular user, product ya post ki information nikalna.
#    Example: /users/10 -> user number 10 ki profile
#
# 2. Record ko update karna (PUT / PATCH)
#    Kaunsa record badalna hai, ye path mein diye gaye ID se pata chalta hai.
#    Example: /products/55 -> product number 55 ko update karna
#
# 3. Record ko delete karna (DELETE)
#    Kaunsa record hatana hai, wo path se identify hota hai.
#    Example: /posts/7 -> post number 7 ko delete karna
#
# 4. Nested / related resource
#    Jab ek resource ke andar dusra resource ho.
#    Example: /users/5/orders/101 -> user 5 ka order number 101
#
# 5. Naam ya slug se resource dhundna
#    ID ki jagah naam ya readable text bhi use ho sakta hai.
#    Example: /blog/python-basics -> "python-basics" wali blog post
#
# 6. File ya folder ka path lena
#    Jab URL mein poora file path dena ho (jisme slash bhi ho sakta hai).
#    Example: /files/docs/notes/chapter1.txt
#
# -----------------------------------------------------
# Real life examples
# -----------------------------------------------------
# Instagram profile  -> /users/virat_kohli
# Amazon product     -> /products/B09XYZ123
# Food order status  -> /orders/9001
# Student result     -> /students/A101/marks
#
# -----------------------------------------------------
# Path parameter vs Query parameter
# -----------------------------------------------------
# Path parameter  -> "KAUNSA" resource chahiye (identify karne ke liye)
#                    Example: /users/5
# Query parameter -> us resource ko filter, sort ya search karna
#                    Example: /users?age=20&city=Delhi
#
# Simple rule:
# Agar value ke bina URL ka matlab hi adhoora hai (jaise kaunsa user?),
# to path parameter. Agar value sirf option ya filter hai,
# to query parameter.

# Video reference: https://www.youtube.com/watch?v=0k4gkV7J6xM&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=3

# ## I. Path Parameters (0:00 - 4:41)

# *   **Definition**: Path parameters URL path ke **dynamic segments** hote hain jo kisi **specific resource** ko identify karne ke liye use hote hain.
# *   **Use Case**: Ye tab kaam aate hain jab humein sabhi resources ke bajaye kisi ek particular resource ka data fetch, update, ya delete karna ho.
# *   **Example Concept**:
#     *   Pehle hum saare patients ka data show kar rahe the via `localhost:8000/view`.
#     *   Ab, agar humein sirf ek specific patient ka data chahiye, toh hum URL ko modify karte hain: `localhost:8000/patient/{patient_id}`.
# *   **Key Characteristics**:
#     *   `{patient_id}` ek **variable** ki tarah treat hota hai.
#     *   Ye **required** hote hain, bina inke request complete nahi hogi.
#     *   Ye majorly retrieval, update, aur delete operations mein use hote hain.


# =====================================================
# Path() FUNCTION
# =====================================================
# Path() path parameter par extra validation aur docs info lagata hai.
# fastapi se import hota hai: from fastapi import Path
#
# Pehla argument ... (Ellipsis) dena hota hai, kyunki path parameter
# hamesha required hota hai.
#
# Important arguments:
# title, description, example -> Swagger docs (/docs) ke liye
# gt, ge, lt, le              -> number validation (>, >=, <, <=)
# min_length, max_length      -> string ki length limit
# pattern                     -> regex se string match karna
#
# Rule toote to FastAPI khud 422 error bhej deta hai.
#
# Yaad rakho:
# Path() -> path parameter ke liye
# Query() -> query parameter ke liye