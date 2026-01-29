from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Define the Database URL (SQLite for now)
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

# 2. Create the Engine (The "Main Connection")
# connect_args={"check_same_thread": False} is needed ONLY for SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a SessionLocal class
# Each instance of this class will be a database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the Base class
# We will inherit from this class to create our Database Models (User, Product, etc.)
Base = declarative_base()

# 5. Dependency (We will use this later in our endpoints)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
