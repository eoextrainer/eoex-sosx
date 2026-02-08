from __future__ import annotations

import pytest
from collections.abc import Generator
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.deps import get_db
from app.core.security import get_password_hash
from app.db.base import Base
from app.main import create_app
from app.models import Role, RoleType, User


@pytest.fixture(name="db_session")
def db_session_fixture() -> Generator[Session, None, None]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    session = TestingSessionLocal()

    admin_role = Role(name=RoleType.ADMIN, description="admin role")
    session.add(admin_role)
    session.commit()

    admin = User(
        email="admin@example.com",
        hashed_password=get_password_hash("Password123!"),
        is_active=True,
    )
    admin.roles.append(admin_role)
    session.add(admin)
    session.commit()

    try:
        yield session
    finally:
        session.close()


@pytest.fixture(name="client")
def client_fixture(db_session: Session) -> TestClient:
    app = create_app()

    def _get_db_override():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = _get_db_override
    return TestClient(app)
