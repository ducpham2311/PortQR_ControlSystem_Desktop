# PortQR_ControlSystem — Desktop MVP

**Stack:** Visual Studio 2022, WPF `net9.0-windows`, FastAPI, Python 3.14, SQL Server 2022 Developer, Windows Authentication.

## Yêu cầu
- Windows 11; Visual Studio 2022 + workload .NET desktop development + .NET 9 SDK.
- Python 3.14 x64.
- SQL Server 2022 Developer.
- Microsoft ODBC Driver 18 for SQL Server.

## Cài đặt
1. Mở SSMS bằng tài khoản Windows có quyền tạo database.
2. Chạy toàn bộ `5_Scripts_And_Tools/init_database.sql`.
3. Mở CMD tại `1_Core_Backend_Python`:
   ```bat
   py -3.14 -m venv .venv
   .venv\Scripts\activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   copy config\settings.env.example config\settings.env
   ```
4. Sửa `SQL_SERVER` trong `config\settings.env` cho đúng instance SQL Server của máy.
5. Chạy API:
   ```bat
   uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```
6. Kiểm tra `http://127.0.0.1:8000/health` và `http://127.0.0.1:8000/docs`.
7. Mở `3_Desktop_App_WPF\PortControl.sln` bằng Visual Studio 2022, chọn `PortControl.WPF` làm Startup Project, nhấn F5.

## Tạo tài khoản ADMIN đầu tiên
Tạo hash:
```bat
py -3.14 5_Scripts_And_Tools\create_password_hash.py "MatKhauManh123!"
```
Sao chép chuỗi hash được in ra, thay `HASH_DAN_VAO_DAY` trong phần hướng dẫn cuối file SQL rồi chạy câu INSERT đó trong SSMS.

## Có trong bản MVP
- API kiểm tra trạng thái, đăng nhập, danh sách trạm/nhân viên.
- CRUD tàu từ giao diện WPF.
- Mỗi tàu được cấp QR UUID lúc tạo. API cập nhật không nhận QR nên không đổi QR khi sửa hồ sơ.
- SQL Server truy cập bằng Windows Authentication.

## Chưa triển khai
Camera/QR scanning trực tiếp, PDA, WebSocket realtime, đồng bộ offline, phân quyền chi tiết theo từng endpoint/trạm, audit đầy đủ, backup tự động, Modbus và phát hiện bất thường. Các phần này cần triển khai và kiểm thử theo thiết bị/quy trình thực tế.
Chỉ chạy localhost trong giai đoạn thử nghiệm; chưa được mở ra LAN/Internet khi chưa bổ sung JWT/session bảo mật, HTTPS, kiểm soát quyền và kiểm thử an ninh.
