# postgres_url = "postgresql://postgres.qmhjgwxgbqdeybwsxmre:KKeu9wSSt6lih9pE@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"
postgres_url = "postgresql://postgres:Z56p4xanwSIpilj1@db.qmhjgwxgbqdeybwsxmre.supabase.co:5432/postgres"
# postgres_url = "postgresql://postgres.abcd1234:x1DlrQC48fMXmTs7@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"



from re import S
from sqlalchemy import table, true
from sqlmodel import SQLModel, Field 
from typing import Optional

class Item(SQLModel, table=true):
    id: Optional[int] =Field(default=None, primary_key=True)
    name: str 
    price: float
    is_offer:bool=False

from sqlmodel import create_engine, Session 

engine = create_engine(postgres_url, echo=True)
from fastapi import FastAPI
from contextlib import asynccontextmanager

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


from contextlib import asynccontextmanager

# @asynccontextmanager
# async def lifespan(app: FastAPI):  # MUST be async def
#     create_db_and_tables()
#     yield


@asynccontextmanager
async  def lifespan(app: FastAPI):
    create_db_and_tables()
    yield
    SQLModel.metadata.drop_all(engine)

app=FastAPI(lifespan=lifespan)
@app.post("/items/")
def create_item(item: Item):
    with Session(engine) as session:
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

from typing import List
from sqlmodel import select

@app.get("/items/", response_model=List[Item])
def read_items():
    with Session(engine) as session:
        items=session.exec(select(Item)).all()
        return items

# https://www.youtube.com/watch?v=VirndPTeRaw