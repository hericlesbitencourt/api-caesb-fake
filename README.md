# API CAESB Fake

Pequena API construída com FastAPI para simular o endpoint `obterImovelCompleto.json` retornando dados de um imóvel.

## Como executar
- Com Poetry (recomendado): `poetry install` e depois `poetry run uvicorn app.main:app --reload --port 8283`
- Alternativamente, usando pip: `pip install -r requirements.txt` e `uvicorn app.main:app --reload --port 8283`
- Usando Docker:
  - `docker build -t api-caesb-fake .`
  - `docker run --rm -p 8283:8283 -v $(pwd)/data:/app/data api-caesb-fake`
- Usando Docker Compose: `docker-compose up --build`

O arquivo SQLite será criado automaticamente em `data/imoveis.db` na primeira execução.

## Endpoints
- `GET /gcom/app/rest/imovel/obterImovelCompleto.json?hidrometro=Y20S276189`

Resposta bem-sucedida:
```json
{
  "retorno": {
    "sucesso": true,
    "imovel": {
      "inscricao": 5193494,
      "endereco": "SHA CH 37 LT 17",
      "complemento": "",
      "numero": "17",
      "localidade": "Arniqueira",
      "idLocalidade": 9,
      "UF": "DF",
      "cidade": "Arniqueira",
      "bairro": "49142",
      "cep": 71961538,
      "idImovelAtividade": 247,
      "imovelAtividade": "RESIDÊNCIA",
      "idImovelCategoria": 1,
      "imovelCategoria": "Residencial",
      "hidrometro": "Y20S276189"
    }
  }
}
```

**Nota:** O serviço verifica primeiro se o hidrômetro existe no banco de dados. Se não existir, gera dados fictícios automaticamente usando a biblioteca Faker e **salva no banco de dados** para consultas futuras. Os dados são consistentes para o mesmo número de hidrômetro (usando o hidrômetro como seed).

- `GET /esb/corporativo/usuarios/retornaUsuario/?matricula=MTR123` (por padrão `indAtivo=S`, use `indAtivo=N` para listar usuários inativos)

Resposta exemplo:
```json
{
  "usuarios": [
    {
      "codOrgao": "001",
      "cpf": "12345678901",
      "dataCadastro": "2021-01-15T08:30:00+00:00",
      "email": "usuario1@example.com",
      "indAtivo": true,
      "localTrabalho": "Sede",
      "matricula": "MTR123",
      "nome": "Maria Silva",
      "telefone": "61999990001",
      "tipoUsuario": "Administrador"
    }
  ]
}
```

**Nota:** O serviço retorna dados do banco de dados mais 3-5 usuários fictícios adicionais gerados automaticamente usando a biblioteca Faker. Os usuários fictícios são **salvos no banco de dados** para consultas futuras. Os dados são consistentes para a mesma matrícula/nome (usando como seed).

## Swagger/Documentação Interativa
- **Swagger UI:** http://localhost:8283/docs
- **ReDoc:** http://localhost:8283/redoc
