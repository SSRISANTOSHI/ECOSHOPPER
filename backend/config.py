import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
    MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
    MYSQL_USER = os.getenv("MYSQL_USER", "root")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "sathvika")
    MYSQL_DB = os.getenv("MYSQL_DB", "ecoshopper")
    OPENFOOD_API = "https://world.openfoodfacts.org/api/v0/product"
    CARBON_API_KEY = os.getenv("CARBON_API_KEY")
    CARBON_API_URL = "https://www.carboninterface.com/api/v1"
