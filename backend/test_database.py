
from sqlalchemy import text
from app.database.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("POSTGRESQL CONNECTION SUCCESSFUL!")
        print(result.scalar())

except Exception as error:
    print("DATABASE CONNECTION FAILED!")
    print(error)
