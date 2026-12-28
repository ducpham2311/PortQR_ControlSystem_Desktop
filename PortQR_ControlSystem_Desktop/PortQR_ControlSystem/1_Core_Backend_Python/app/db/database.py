import pyodbc
from app.core.config import settings

def get_connection():
    trust = "yes" if settings.sql_trust_server_certificate.lower() in ("yes", "true", "1") else "no"
    connection_string = (
        f"DRIVER={{{settings.sql_driver}}};SERVER={settings.sql_server};"
        f"DATABASE={settings.sql_database};Trusted_Connection=yes;"
        f"Encrypt=yes;TrustServerCertificate={trust};"
    )
    return pyodbc.connect(connection_string, timeout=5)
