from fastapi import FastAPI


app = FastAPI()


@app.get("/requests")
def get_my_reqests():
    return "Hello world!"
