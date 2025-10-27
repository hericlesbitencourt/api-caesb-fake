from faker import Faker
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.imovel import Imovel as ImovelModel
from app.schemas.imovel import Imovel as ImovelSchema

router = APIRouter(prefix="/gcom/app/rest/imovel", tags=["imovel"])
fake = Faker("pt_BR")


@router.get("/obterImovelCompleto.json")
def obter_imovel_completo(
    hidrometro: str = Query(..., description="Número do hidrômetro"),
    db: Session = Depends(get_db),
):
    """Return the complete property information filtered by hydrometer number.
    Checks database first, if not found generates and saves fake data."""
    
    # Check if hidrometro already exists in database
    existing_imovel = (
        db.query(ImovelModel)
        .filter(ImovelModel.hidrometro == hidrometro)
        .first()
    )
    
    if existing_imovel:
        # Return existing data from database
        imovel_schema = ImovelSchema.model_validate(existing_imovel)
        return {
            "retorno": {
                "sucesso": True,
                "imovel": imovel_schema.model_dump_with_aliases(),
            }
        }
    
    # Use hidrometro as seed for consistent fake data per hidrometro
    Faker.seed(hash(hidrometro) % (2**32))
    
    # Generate fake imovel data
    fake_imovel_data = {
        "inscricao": fake.random_int(min=1000000, max=9999999),
        "endereco": fake.street_name().upper(),
        "complemento": fake.random_element(elements=("", "APTO 101", "CASA", "BLOCO A")),
        "numero": str(fake.building_number()),
        "localidade": fake.city(),
        "id_localidade": fake.random_int(min=1, max=50),
        "uf": "DF",
        "cidade": fake.city(),
        "bairro": str(fake.random_int(min=10000, max=99999)),
        "cep": fake.random_int(min=70000000, max=73999999),
        "id_imovel_atividade": fake.random_int(min=1, max=500),
        "imovel_atividade": fake.random_element(elements=("RESIDÊNCIA", "COMERCIAL", "INDUSTRIAL", "PÚBLICO")),
        "id_imovel_categoria": fake.random_int(min=1, max=5),
        "imovel_categoria": fake.random_element(elements=("Residencial", "Comercial", "Industrial", "Público", "Misto")),
        "hidrometro": hidrometro,
    }
    
    # Save to database
    new_imovel = ImovelModel(**fake_imovel_data)
    db.add(new_imovel)
    db.commit()
    db.refresh(new_imovel)
    
    # Convert to schema and return
    imovel_schema = ImovelSchema.model_validate(new_imovel)
    return {
        "retorno": {
            "sucesso": True,
            "imovel": imovel_schema.model_dump_with_aliases(),
        }
    }

