from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Database URL Configuration
# This URL points to the 'db' service in our docker-compose.yml
DATABASE_URL = "postgresql://admin:password123@db/uber_lite_db"

# 2. SQLAlchemy Engine
# The engine is the entry point to the database.
engine = create_engine(DATABASE_URL)

# 3. SessionLocal
# Each instance of SessionLocal will be a new database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base
# We will inherit from this class to create each of the ORM models.
Base = declarative_base()