from typing import Optional

from faker import Faker
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.usuario import Usuario as UsuarioModel
from app.schemas.usuario import Usuario as UsuarioSchema
from app.schemas.usuario import UsuariosResponse

router = APIRouter(prefix="/esb/corporativo/usuarios", tags=["usuarios"])

fake = Faker("pt_BR")


@router.get("/retornaUsuario/")
def retorna_usuario(
    matricula: Optional[str] = Query(default=None),
    nome: Optional[str] = Query(default=None),
    ind_ativo: str = Query(default="S", alias="indAtivo"),
    db: Session = Depends(get_db),
) -> dict:
    """Return a list of users filtered by matricula or nome."""
    normalized_ind_ativo = ind_ativo.upper()
    if normalized_ind_ativo not in {"S", "N"}:
        raise HTTPException(
            status_code=400,
            detail="Parâmetro indAtivo deve ser 'S' ou 'N'.",
        )

    # Query database for matching users
    stmt = select(UsuarioModel).where(
        UsuarioModel.ind_ativo == (normalized_ind_ativo == "S")
    )

    if matricula:
        stmt = stmt.where(UsuarioModel.matricula == matricula)
    if nome:
        like_pattern = f"%{nome}%"
        stmt = stmt.where(UsuarioModel.nome.ilike(like_pattern))

    usuarios_db = db.execute(stmt).scalars().all()

    # Convert database users to list
    usuarios_list = [
        UsuarioSchema.model_validate(usuario) for usuario in usuarios_db
    ]

    # If no results from database, generate and save fake users
    if not usuarios_list:
        # Generate seed based on search parameters
        seed_value = hash(f"{matricula or 'none'}{nome or 'none'}{normalized_ind_ativo}")
        
        # Generate 5 fake users
        num_fake_users = 5
        attempts = 0
        max_attempts = num_fake_users * 3  # Allow multiple attempts
        
        while len(usuarios_list) < num_fake_users and attempts < max_attempts:
            attempts += 1
            
            # Use unique seed for each attempt
            Faker.seed(seed_value + attempts)
            
            # Generate fake matricula
            fake_matricula = f"MTR{fake.random_int(min=10000, max=99999)}"
            
            # Check if matricula already exists
            existing_matricula = db.execute(
                select(UsuarioModel).where(UsuarioModel.matricula == fake_matricula)
            ).scalar_one_or_none()
            
            if existing_matricula:
                continue  # Skip this iteration and try again
            
            # Generate fake CPF
            fake_cpf = fake.cpf()
            
            # Check if CPF already exists
            existing_cpf = db.execute(
                select(UsuarioModel).where(UsuarioModel.cpf == fake_cpf)
            ).scalar_one_or_none()
            
            if existing_cpf:
                continue  # Skip this iteration and try again
            
            fake_user_data = {
                "cod_orgao": fake.bothify(text="###"),
                "cpf": fake_cpf,
                "data_cadastro": fake.date_time_this_decade(),
                "email": fake.email(),
                "ind_ativo": normalized_ind_ativo == "S",
                "local_trabalho": fake.city(),
                "matricula": fake_matricula,
                "nome": fake.name(),
                "telefone": fake.cellphone_number()[0:15],
                "tipo_usuario": fake.random_element(
                    elements=["Administrador", "Operador", "Consulta"]
                ),
            }
            
            try:
                # Save to database
                new_usuario = UsuarioModel(**fake_user_data)
                db.add(new_usuario)
                db.commit()
                db.refresh(new_usuario)
                
                # Add to response list
                usuarios_list.append(UsuarioSchema.model_validate(new_usuario))
            except Exception as e:
                db.rollback()
                print(f"Error saving fake user: {e}")
                continue  # Try again with a different seed

    response = UsuariosResponse(usuarios=usuarios_list)
    return response.model_dump_with_aliases()