from app.database.base import Base
from app.database.connection import engine
import app.models

def create_tables():
    Base.metadata.create_all(engine)
    print("Таблицы созданы")

if __name__ == "__main__":
    create_tables()