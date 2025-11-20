import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from unittest.mock import patch

from app.database.connection import Base, get_db

SQLALCHEMY_TEST_DATABASE_URL = 'sqlite:///:memory:'

@pytest.fixture(scope="function")
def test_engine():
    engine = create_engine(
        SQLALCHEMY_TEST_DATABASE_URL,
        connect_args= {'check_same_thread': False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture(scope='function')
def db_session(test_engine):
    testing_session = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    session =  testing_session()
    try:
        yield session
    finally:
        session.close()
