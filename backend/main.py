from fastapi import FastAPI

# Create the FastAPI app instance
app = FastAPI()

# Define your first endpoint
@app.get("/hello")
def hello_world():
    return {"message": "Hello, World!"}