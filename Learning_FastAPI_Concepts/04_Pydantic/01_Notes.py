# =====================================================
# PYDANTIC
# =====================================================
# Pydantic ek Python library hai jo data validation aur data parsing
# ka kaam karti hai. FastAPI andar se Pydantic hi use karta hai.
#
# Kaam kya hai?
# Hum ek class (model) banate hain jisme fields aur unke type likhte hain.
# Pydantic check karta hai ki aaya hua data wahi type aur rules follow
# kar raha hai ya nahi.
#
# Model kaise banta hai?
# BaseModel class ko inherit karke:
# from pydantic import BaseModel
# class User(BaseModel):
#     name: str
#     age: int
#
# Pydantic kya kya karta hai?
# 1. Validation -> galat type ya galat data par error deta hai
# 2. Type conversion -> "25" (string) ko automatically 25 (int) bana deta hai
# 3. Default values -> field ko default value de sakte hain
# 4. Optional fields -> Optional ya None ke saath field optional ban jata hai
# 5. Extra rules -> Field() se min/max length, gt, ge, lt, le laga sakte hain
#
# FastAPI mein Pydantic kahan use hota hai?
# 1. Request body (POST/PUT mein bheja gaya JSON data)
# 2. Response model (response ka format tay karna)
# 3. Swagger docs (/docs) apne aap ban jaate hain
#
# Validation fail hone par:
# FastAPI 422 Unprocessable Entity error bhejta hai, aur batata hai
# ki kaunsi field mein kya galti hai.
#
# Important points:
# 1. Model ka naam aksar capital se shuru hota hai (User, Item).
# 2. Model ko dict mein badalne ke liye model_dump() use hota hai
#    (Pydantic v2). Purane version mein dict() tha.
# 3. Model banate waqt data galat ho to ValidationError aata hai.
#
# Path/Query vs Pydantic:
# Path, Query parameter -> URL se aane wala chhota data
# Pydantic model        -> request body ka poora structured data