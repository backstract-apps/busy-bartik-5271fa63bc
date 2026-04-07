

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cd7e1d12be6d425db650010dcd9e32cd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1NjQ4MjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2N2U5LTAxMDEtNzg5MC05ZWMxLTQ4YTllNGQ1NmYyMiJdfSwicnciOnsibnMiOlsiMDE5ZDY3ZTktMDEwMS03ODkwLTllYzEtNDhhOWU0ZDU2ZjIyIl19fSwicmlkIjoiN2U5ODg2NjEtNDNjYS00NWY3LWJjNzgtMmFiMWViNDg1MTI2In0.Nk5H_y9PB1c_vzcw0RMcBoFFK5OtG91tSE-iCXXHcCnTqGYmT_Y5ZuRmzPtN9JyeM07sIkbOT6jjQmZHStczDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

