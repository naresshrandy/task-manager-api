from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# This creates (or connects to) a file called tasks.db in your project folder
DATABASE_URL = "sqlite:///./tasks.db"

# The engine is the actual connection to the database
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal is what we use to talk to the database (run queries)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the foundation all our database models will inherit from
Base = declarative_base()