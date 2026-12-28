from uuid import uuid4
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.db.database import get_connection

router = APIRouter(prefix="/api/vessels", tags=["vessels"])

class VesselInput(BaseModel):
    registration_no: str = Field(min_length=1, max_length=50)
    vessel_name: str = Field(min_length=1, max_length=150)
    owner_name: str = Field(default="", max_length=150)
    station_id: int | None = None

@router.get("")
def list_vessels():
    with get_connection() as conn:
        rows = conn.cursor().execute(
            "SELECT VesselId, RegistrationNo, VesselName, OwnerName, StationId, QrCode FROM dbo.Vessels ORDER BY VesselId DESC"
        ).fetchall()
    return [{"id":r.VesselId,"registration_no":r.RegistrationNo,"vessel_name":r.VesselName,
             "owner_name":r.OwnerName,"station_id":r.StationId,"qr_code":str(r.QrCode)} for r in rows]

@router.post("")
def create_vessel(data: VesselInput):
    qr = str(uuid4())
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT dbo.Vessels(RegistrationNo,VesselName,OwnerName,StationId,QrCode) OUTPUT INSERTED.VesselId VALUES(?,?,?,?,?)",
                data.registration_no, data.vessel_name, data.owner_name, data.station_id, qr
            )
            vessel_id = cur.fetchone()[0]
            conn.commit()
        return {"id":vessel_id,"qr_code":qr}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Không thể thêm tàu: {exc}")

@router.put("/{vessel_id}")
def update_vessel(vessel_id: int, data: VesselInput):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "UPDATE dbo.Vessels SET RegistrationNo=?,VesselName=?,OwnerName=?,StationId=?,UpdatedAt=SYSUTCDATETIME() WHERE VesselId=?",
            data.registration_no, data.vessel_name, data.owner_name, data.station_id, vessel_id
        )
        changed = cur.rowcount
        conn.commit()
    if changed == 0:
        raise HTTPException(status_code=404, detail="Không tìm thấy tàu")
    return {"updated":True,"vessel_id":vessel_id,"qr_unchanged":True}

@router.delete("/{vessel_id}")
def delete_vessel(vessel_id: int):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("DELETE dbo.Vessels WHERE VesselId=?", vessel_id)
        changed = cur.rowcount
        conn.commit()
    if changed == 0:
        raise HTTPException(status_code=404, detail="Không tìm thấy tàu")
    return {"deleted":True}
