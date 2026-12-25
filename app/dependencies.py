from collections.abc import Generator

from sqlalchemy.orm import Session

from app.core.database import database


def get_db() -> Generator[Session, None, None]:
    with database.session_factory() as session:
        yield session
