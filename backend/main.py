from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/calculate")
def calculate_score(points: int):
    # TYPE_ERROR: Cannot add string to integer
    bonus = "10" 
    
    # LOGIC BUG: Score should never be negative, but this allows it
    total = points - 100 
    
    return {"final_score": total + bonus}