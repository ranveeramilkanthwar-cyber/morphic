from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import random, math, time

app = FastAPI(title="Morphic API", description="Liquid Crystal Product Showcase", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

products = [
    {"id":"prism-one","name":"Prism One","tagline":"The world morphs around you","category":"Spatial Audio","price":599,"color":"#a855f7","secondaryColor":"#ec4899","material":"Liquid-metal alloy","weight":"198g","features":["360 spatial audio","Adaptive noise cancellation","Quantum mesh drivers","72-hour battery","Haptic feedback"],"rating":4.9,"reviews":2847,"stock":47,"inStock":True,"badge":"Best Seller"},
    {"id":"aurora-x","name":"Aurora X","tagline":"Light bends to your will","category":"Holographic Display","price":1299,"color":"#06b6d4","secondaryColor":"#6366f1","material":"Photonic crystal glass","weight":"342g","features":["8K holographic projection","Touch-through interface","Self-healing nano-coating","Neural tracking","Infinite contrast"],"rating":4.8,"reviews":1203,"stock":12,"inStock":True,"badge":"New"},
    {"id":"flux-ring","name":"Flux Ring","tagline":"Wear the future","category":"Smart Wearable","price":399,"color":"#22c55e","secondaryColor":"#f59e0b","material":"Bio-titanium composite","weight":"12g","features":["Biometric scanner","Contactless payments","Health monitoring","Gesture control","UV-reactive surface"],"rating":4.7,"reviews":4521,"stock":234,"inStock":True,"badge":"Top Rated"},
    {"id":"void-frame","name":"Void Frame","tagline":"See what others cannot","category":"AR Glasses","price":2199,"color":"#f97316","secondaryColor":"#ef4444","material":"Carbon-fiber metamaterial","weight":"89g","features":["Real-time AR overlay","120 field of view","Eye-tracking at 240Hz","LiDAR depth sensing","Photochromic adaptation"],"rating":4.6,"reviews":876,"stock":0,"inStock":False,"badge":"Sold Out"}
]

class CartItem(BaseModel):
    productId: str
    quantity: int = 1

class ContactForm(BaseModel):
    name: str
    email: str
    message: str
    product: Optional[str] = None

@app.get("/")
def root(): return {"message":"Morphic API - The future is liquid","version":"1.0.0"}

@app.get("/api/products")
def get_products(category: Optional[str]=None, inStock: Optional[bool]=None, sort: Optional[str]=None):
    result = products.copy()
    if category: result = [p for p in result if category.lower() in p["category"].lower()]
    if inStock is not None: result = [p for p in result if p["inStock"]==inStock]
    if sort=="price_asc": result.sort(key=lambda p: p["price"])
    elif sort=="price_desc": result.sort(key=lambda p: p["price"], reverse=True)
    elif sort=="rating": result.sort(key=lambda p: p["rating"], reverse=True)
    return {"success":True,"data":result,"total":len(result)}

@app.get("/api/products/{product_id}")
def get_product(product_id: str):
    product = next((p for p in products if p["id"]==product_id), None)
    if not product: raise HTTPException(status_code=404, detail="Product not found")
    return {"success":True,"data":product}

@app.get("/api/morphic-effect")
def get_morphic_data():
    t = time.time()
    points = [{"x":math.cos((i/20)*math.pi*2)*(1+0.3*math.sin(t+(i/20)*math.pi*6)),"y":math.sin((i/20)*math.pi*2)*(1+0.3*math.sin(t+(i/20)*math.pi*6)),"z":math.sin(t*0.5+(i/20)*math.pi*2)} for i in range(20)]
    return {"success":True,"timestamp":t,"morphPoints":points,"viscosity":round(0.5+0.3*math.sin(t*0.7),3)}

@app.post("/api/cart")
def add_to_cart(item: CartItem):
    product = next((p for p in products if p["id"]==item.productId), None)
    if not product: raise HTTPException(status_code=404, detail="Product not found")
    if not product["inStock"]: raise HTTPException(status_code=400, detail="Out of stock")
    return {"success":True,"message":f"{product['name']} added to cart","total":product["price"]*item.quantity}

@app.post("/api/contact")
def send_contact(form: ContactForm):
    return {"success":True,"message":"Message received. We will contact you within 24 hours.","ticketId":f"MRP-{random.randint(10000,99999)}"}

@app.get("/api/stats")
def get_stats():
    return {"success":True,"stats":{"products":len(products),"avgRating":round(sum(p["rating"] for p in products)/len(products),1),"totalReviews":sum(p["reviews"] for p in products),"inStock":sum(1 for p in products if p["inStock"])}}

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3003)

<!-- feat: bootstrap FastAPI app with CORS middleware -->

<!-- feat: define product catalog (4 premium products) -->

<!-- feat: GET /api/products with filtering -->

<!-- feat: GET /api/products/:id single product -->

<!-- feat: GET /api/morphic-effect dynamic wave data -->

<!-- feat: POST /api/cart add to cart endpoint -->

<!-- feat: POST /api/contact with ticket generation -->

<!-- feat: GET /api/stats platform metrics -->
