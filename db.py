from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE=os.getenv("DATABASE_URL")

engine=create_engine(DATABASE)

sessionlocal=sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base=declarative_base()