from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def hello():

    return [1,2,3,5,65,5]

@app.get("/list")
def list():
    return print("This is a simple FastAPI application. It has two endpoints: the root endpoint (/) that returns a 'Hello World' message, and the /about endpoint that provides information about the application.")

