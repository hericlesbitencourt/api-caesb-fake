from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.db.session import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    cod_orgao = Column(String, nullable=False)
    cpf = Column(String, nullable=False, unique=True)
    data_cadastro = Column(DateTime(timezone=True), server_default=func.now())
    email = Column(String, nullable=False)
    ind_ativo = Column(Boolean, nullable=False, default=True)
    local_trabalho = Column(String, nullable=True)
    matricula = Column(String, nullable=False, unique=True, index=True)
    nome = Column(String, nullable=False, index=True)
    telefone = Column(String, nullable=True)
    tipo_usuario = Column(String, nullable=False)

