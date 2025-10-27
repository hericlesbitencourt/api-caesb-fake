from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class Usuario(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    cod_orgao: str = Field(serialization_alias="codOrgao")
    cpf: str
    data_cadastro: datetime | None = Field(
        default=None, serialization_alias="dataCadastro"
    )
    email: str
    ind_ativo: bool = Field(serialization_alias="indAtivo")
    local_trabalho: str | None = Field(
        default=None, serialization_alias="localTrabalho"
    )
    matricula: str
    nome: str
    telefone: str | None
    tipo_usuario: str = Field(serialization_alias="tipoUsuario")

    def model_dump_with_aliases(self) -> dict:
        """Return dictionary using required output aliases."""
        return self.model_dump(by_alias=True)


class UsuariosResponse(BaseModel):
    usuarios: list[Usuario]

    def model_dump_with_aliases(self) -> dict:
        """Return response payload with alias-friendly field names."""
        return {
            "usuarios": [
                usuario.model_dump_with_aliases() for usuario in self.usuarios
            ]
        }
