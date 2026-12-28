from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    sql_server: str = "localhost"
    sql_database: str = "PortQR_ControlSystem"
    sql_driver: str = "ODBC Driver 18 for SQL Server"
    sql_trust_server_certificate: str = "yes"
    model_config = SettingsConfigDict(env_file="config/settings.env", extra="ignore")

settings = Settings()
