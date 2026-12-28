from fastapi import APIRouter
from app.db.database import get_connection

router = APIRouter(prefix="/api/stations", tags=["stations"])

@router.get("")
def list_stations():
    with get_connection() as conn:
        rows = conn.cursor().execute("SELECT StationId,StationCode,StationName,IsActive FROM dbo.Stations ORDER BY StationName").fetchall()
    return [{"id":r.StationId,"code":r.StationCode,"name":r.StationName,"active":bool(r.IsActive)} for r in rows]
