from fastapi import FastAPI
from app.api import auth_routes, vessel_routes, station_routes, user_routes

app = FastAPI(title="PortQR API", version="0.1.0")
app.include_router(auth_routes.router)
app.include_router(vessel_routes.router)
app.include_router(station_routes.router)
app.include_router(user_routes.router)

@app.get("/health")
def health():
    return {"status":"ok","service":"PortQR API"}
