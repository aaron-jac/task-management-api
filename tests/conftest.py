import pytest
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from database import Base, engine
import models
from fastapi.testclient import TestClient
from main import app
from database import get_db

TEST_DATABASE_URL = engine.url.set(
    database="task_management_test"
)

if TEST_DATABASE_URL == engine.url:
    raise RuntimeError("Test database must be different")

test_engine = create_engine(TEST_DATABASE_URL)


@pytest.fixture(scope="session")
def setup_database():
    Base.metadata.create_all(bind=test_engine)

    yield

    test_engine.dispose()

@pytest.fixture
def db_session(setup_database):
    connection = test_engine.connect()
    transaction = connection.begin()

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )

    try:
        yield db
    finally:
        db.close()
        transaction.rollback()
        connection.close()

@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)