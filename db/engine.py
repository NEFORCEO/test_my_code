from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import config

engine = create_async_engine(url=config.URL)
async_session = async_sessionmaker(bind=engine, expire_on_commit=False)

