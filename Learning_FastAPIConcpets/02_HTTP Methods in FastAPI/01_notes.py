# ## Patient Management System API aur HTTP Methods: Notes

# Is project mein hum ek 'Patient Management System' ke liye API bana rahe hain. Filhal hum database ki jagah `JSON` file ka use kar rahe hain. Niche iske main concepts diye gaye hain:

# ### 1. Project Overview (00:46)

# *   **Goal:** Doctor ke liye ek digital system banana jahan wo patients ka record maintain kar sakein.
# *   **Data Storage:** Filhal `patients.json` file ka use ho raha hai jisme patients ka data store hota hai.
# *   **Backend Task:** Hum ek API develop kar rahe hain jisme CRUD operations (Create, Retrieve, Update, Delete) ke liye endpoints honge.

# ### 2. HTTP Methods (CRUD Operations) (05:46)

# Dynamic software mein user interactions ko 4 parts mein divide kiya gaya hai, jise **CRUD** kehte hain:

# *   **Create (POST):** Naya data add karne ke liye (e.g., naya patient record).
# *   **Retrieve (GET):** Data access ya view karne ke liye (e.g., patient list dekhna).
# *   **Update (PUT):** Existing data mein badlav (change) karne ke liye.
# *   **Delete (DELETE):** Data ko system se hatane ke liye.

# ### 3. Python & FastAPI Implementation (20:21)

# *   **Helper Function:** `json` module ka use karke `load_data()` function banaya gaya hai, jo `patients.json` file se data read karke return karta hai.
#     *   `import json` use hota hai file handle karne ke liye.
# *   **Endpoint Creation:** Fast API mein endpoint banane ke liye `@app.get("/view")` jaise decorators use hote hain.
# *   **Flow:**
#     1.  Client endpoint hit karta hai.
#     2.  Function `load_data()` call karta hai.
#     3.  Data client ko response ke roop mein bhej diya jata hai.

# ### Quick Summary

# *   API ek bridge ki tarah kaam karti hai client aur server ke beech.
# *   HTTP methods (GET, POST, etc.) server ko batate hain ki kis tarah ka operation perform karna hai.