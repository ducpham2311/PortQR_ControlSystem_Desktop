from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.db.database import get_connection
from app.core.security import verify_password

router = APIRouter(prefix="/api/auth", tags=["auth"])

class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=100)
    password: str = Field(min_length=1, max_length=200)

@router.post("/login")
def login(payload: LoginRequest):
    with get_connection() as conn:
        row = conn.cursor().execute(
            "SELECT UserId, Username, PasswordHash, RoleCode, StationId, IsActive FROM dbo.Users WHERE Username=?",
            payload.username
        ).fetchone()
    if not row or not row.IsActive or not verify_password(payload.password, row.PasswordHash):
        raise HTTPException(status_code=401, detail="Tên đăng nhập hoặc mật khẩu không đúng")
    # Bản MVP trả thông tin người dùng; chưa phát token bảo mật.
    return {"user_id": row.UserId, "username": row.Username, "role": row.RoleCode, "station_id": row.StationId}
