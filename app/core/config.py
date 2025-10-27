from pathlib import Path


class Settings:
    """Application configuration settings."""

    def __init__(self) -> None:
        base_dir = Path(__file__).resolve().parent.parent.parent
        data_dir = base_dir / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        db_path = data_dir / "imoveis.db"
        self.database_url = f"sqlite:///{db_path}"


settings = Settings()
