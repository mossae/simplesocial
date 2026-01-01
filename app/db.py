#object relational mapping 
#sqlalchemy
from collections.abc import AsyncGenerator
import uuid 
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, relationship
from datetime import datetime
DATABASE_URL= "sqlite+aiosqlite:///./test.db"
# this allpow us to connect to a local databse file in the porject directory in our system
class Post(DeclarativeBase): # this tells computer that we are makign a databasemodel and we are fgonna store it in our database
    __tablename__="posts"
    id=Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    caption=Column(Text)
    url=Column(String, nullable=False)
    file_type=Column(String, nullable=False)
    file_name=Column(String, nullable=False)
    created_at= Column(DateTime, default=datetime.utcnow)

engine=create_async_engine(DATABASE_URL)
async_session_maker= async_sessionmaker(engine, expire_on_commit=False)
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(DeclarativeBase.metadata.create_all)
        #creates all tables

    async def get_async_session()->  AsyncGenerator[AsyncSession, None]:
        async with async_session_maker() as session:
         yield session
         #creates session through which we can acess db asynchronously