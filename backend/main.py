from fastapi import FastAPI 
app = FastAPI() 
@app.get("/") 
def root(): 
    return {"message": "Code Review AI backend is running"} 
