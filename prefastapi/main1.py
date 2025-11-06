# main.py

from contextlib import asynccontextmanager
from typing import List, Optional

from fastapi import Depends, FastAPI
from sqlmodel import Field, Session, SQLModel, create_engine, select

# 1. Define the Database Model
class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    price: float
    is_offer: bool = False

# 2. Setup the Database Connection
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# The echo=True argument will print the SQL statements it executes
engine = create_engine(sqlite_url, echo=True)

def create_db_and_tables():
    """Creates the database and the Item table if they don't exist."""
    SQLModel.metadata.create_all(engine)

# 3. Use the Lifespan Context Manager
# This function will run `create_db_and_tables` when the app starts.
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up... creating database and tables.")
    create_db_and_tables()
    yield
    print("Shutting down...")

# Pass the lifespan manager to the FastAPI app
app = FastAPI(lifespan=lifespan)

# 4. Create a Dependency for the Database Session
def get_session():
    """Provides a database session to the path operation function."""
    with Session(engine) as session:
        yield session

# 5. Define API Endpoints
@app.post("/items/", response_model=Item)
def create_item(item: Item, session: Session = Depends(get_session)):
    """
    Create a new item and add it to the database.
    The 'session' is injected by the `Depends(get_session)` dependency.
    """
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

@app.get("/items/", response_model=List[Item])
def read_items(session: Session = Depends(get_session)):
    """
    Read all items from the database.
    The 'session' is injected by the `Depends(get_session)` dependency.
    """
    items = session.exec(select(Item)).all()
    return items


#32.15