from fastapi import APIRouter
from app.db.database import get_connection

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("")
def list_users():
    with get_connection() as conn:
        rows = conn.cursor().execute("SELECT UserId,Username,FullName,RoleCode,StationId,IsActive FROM dbo.Users ORDER BY Username").fetchall()
    return [{"id":r.UserId,"username":r.Username,"full_name":r.FullName,"role":r.RoleCode,
             "station_id":r.StationId,"active":bool(r.IsActive)} for r in rows]
