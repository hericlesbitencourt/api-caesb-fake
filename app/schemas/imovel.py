from pydantic import BaseModel, ConfigDict, Field


class Imovel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    inscricao: int
    endereco: str
    complemento: str = ""
    numero: str
    localidade: str
    id_localidade: int = Field(serialization_alias="idLocalidade")
    uf: str = Field(serialization_alias="UF")
    cidade: str
    bairro: str
    cep: int
    id_imovel_atividade: int = Field(serialization_alias="idImovelAtividade")
    imovel_atividade: str = Field(serialization_alias="imovelAtividade")
    id_imovel_categoria: int = Field(serialization_alias="idImovelCategoria")
    imovel_categoria: str = Field(serialization_alias="imovelCategoria")
    hidrometro: str

    def model_dump_with_aliases(self) -> dict:
        """Helper to dump data with API-required aliases."""
        return self.model_dump(by_alias=True)

