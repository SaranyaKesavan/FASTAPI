from fastapi import FastAPI
# from fastapi.pa

app = FastAPI()

@app.get("/")
def test():
    return {"message": "Hello World"}



@app.post("/createposts")
def create_post(payload: dict ):
    return {"message": "Post created successfully"}