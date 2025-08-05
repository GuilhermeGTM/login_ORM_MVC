from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

CONEXAO = "sqlite:///meu_banco.db"

engine = create_engine(CONEXAO, echo=False)
SessionLocal = sessionmaker(bind=engine)
db =  SessionLocal()
Base = declarative_base()

class Pessoa(Base):
    __tablename__ = "Pessoa"
    id = Column(Integer, primary_key=True)
    nome = Column(String(50))
    email = Column(String(100))
    senha = Column(String(100))

Base.metadata.create_all(engine)