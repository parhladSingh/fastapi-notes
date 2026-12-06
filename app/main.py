from fastapi import FastAPI
from routes import note_routes

app = FastAPI(title="Notes API")

#now we connecting the all routes with app
app.include_router(note_routes.router)


#this is the simple check for checking that server is running or not 
@app.get("/")
def home():
    return {"message":"Notes API is running"}
