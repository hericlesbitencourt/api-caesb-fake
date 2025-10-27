from sqlalchemy import Column, Integer, String

from app.db.session import Base


class Imovel(Base):
    __tablename__ = "imoveis"

    inscricao = Column(Integer, primary_key=True, index=True)
    endereco = Column(String, nullable=False)
    complemento = Column(String, nullable=True)
    numero = Column(String, nullable=False)
    localidade = Column(String, nullable=False)
    id_localidade = Column(Integer, nullable=False)
    uf = Column(String, nullable=False)
    cidade = Column(String, nullable=False)
    bairro = Column(String, nullable=False)
    cep = Column(Integer, nullable=False)
    id_imovel_atividade = Column(Integer, nullable=False)
    imovel_atividade = Column(String, nullable=False)
    id_imovel_categoria = Column(Integer, nullable=False)
    imovel_categoria = Column(String, nullable=False)
    hidrometro = Column(String, unique=True, nullable=False, index=True)

