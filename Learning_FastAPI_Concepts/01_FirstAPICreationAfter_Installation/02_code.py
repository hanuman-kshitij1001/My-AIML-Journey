from fastapi import FastAPI
app = FastAPI()
@app.get("/") 
def hello():
    return {"message": "Hello World"}

@app.get("/about")
def about():
    return {"message": "This is a simple FastAPI application. It has two endpoints: the root endpoint (/) that returns a 'Hello World' message, and the /about endpoint that provides information about the application."}