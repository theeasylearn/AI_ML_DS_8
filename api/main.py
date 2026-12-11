from fastapi import FastAPI
from datetime import datetime as dt 
product_catalog = [
    {"product_id": 1, "name": "Laptop", "price_inr": 55000, "in_stock": True},
    {"product_id": 2, "name": "Wireless Mouse", "price_inr": 799, "in_stock": True},
    {"product_id": 3, "name": "Monitor 24 inch", "price_inr": 11500, "in_stock": False},
    {"product_id": 4, "name": "Mechanical Keyboard", "price_inr": 2499, "in_stock": True},
    {"product_id": 5, "name": "External Hard Disk 1TB", "price_inr": 4599, "in_stock": True},
    {"product_id": 6, "name": "USB Pen Drive 64GB", "price_inr": 599, "in_stock": False},
    {"product_id": 7, "name": "Wireless Headphones", "price_inr": 1999, "in_stock": True},
    {"product_id": 8, "name": "Webcam HD", "price_inr": 1499, "in_stock": True},
    {"product_id": 9, "name": "Laser Printer", "price_inr": 12999, "in_stock": False},
    {"product_id": 10, "name": "WiFi Router", "price_inr": 2299, "in_stock": True}
]
# create object of FastAPI class 
app = FastAPI()

@app.get("/date")
def getDate():
    today = dt.now()
    return {"day":today.day,"month":today.month,"year":today.year}

@app.get("/time")
def getTime():
    time = dt.now()
    return {"hour":time.hour,"minute":time.minute,"seconds":time.second}

@app.get("/products")
def getProducts():
    return product_catalog

@app.get("/feature-product")
def getFeatureProduct():
    return product_catalog[1]

# http://127.0.0.1:8000/simple-interest?amount=1000&rate=10.5&year=1
@app.get("/simple-interest")
def simple_interest(amount : int, rate : float, year : float):
    interest = (amount * rate * year) / 100
    return {"simple_interest":interest}

