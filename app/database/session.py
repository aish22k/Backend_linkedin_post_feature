from  sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from settings import setting
from logs.logs_uttils import get_logger
logger=get_logger("database-session")
def create_db():
    try:
        database_url=setting.DATABASE_URL
        logger.info("db Url is feched from env")
        if database_url is None:
            raise ValueError("DATABASE_URL enviroment variable is not set")
        
        engine=create_engine(
        database_url,
        pool_size=30,
        max_overflow=50,
        pool_timeout=60,
        )
        logger.info("db engine created")
        return engine
    
    except Exception :
        logger.error("error in createing engine")
       


engine=create_db()

SessionLocal =sessionmaker(
    bind=engine,
    
)
logger.info("sessin created")
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        logger.info("db is closed")
