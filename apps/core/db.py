import mongoengine
import os
from dotenv import load_dotenv

load_dotenv()  # Charge les variables .env

def connect_db():
    mongoengine.connect(
        db=os.getenv("MONGO_DB_NAME"),
        host=os.getenv("MONGO_DB_HOST"),
        port=int(os.getenv("MONGO_DB_PORT")),
        username=os.getenv("MONGO_DB_USER") or None,
        password=os.getenv("MONGO_DB_PASS") or None,
    )
