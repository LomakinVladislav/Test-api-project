import pytest

from api.auth_api import AuthApi
from api.notes_api import NotesApi
from utils.config import (
    USER1_EMAIL,
    USER1_PASSWORD,
    USER2_EMAIL,
    USER2_PASSWORD,
)
from utils.data_test import data_for_create_note
from utils.helpers import get_note_id_by_title


@pytest.fixture(scope="session")
def auth_api():
    return AuthApi()


@pytest.fixture(scope="session")
def auth_token(auth_api):
    return auth_api.get_token(USER1_EMAIL, USER1_PASSWORD)


@pytest.fixture
def notes_client(auth_token):
    return NotesApi(token=auth_token)


@pytest.fixture
def note_id(notes_client):
    title, content = data_for_create_note()

    resp = notes_client.create_note(title, content)
    assert resp.status_code == 201, (
        f"Expected 201, got {resp.status_code}. "
        f"Body: {resp.text}"
    )

    return get_note_id_by_title(notes_client, title)


@pytest.fixture
def teardown_note(notes_client):
    list_id = []
    yield list_id
    for i in list_id:
        notes_client.delete_note(i)


@pytest.fixture
def setup_teardown_note(note_id, teardown_note):
    yield note_id
    teardown_note.append(note_id)


@pytest.fixture
def notes_client_without_token():
    return NotesApi(token=None)


@pytest.fixture
def notes_client_with_invalid_token():
    return NotesApi(token="invalid_token")


@pytest.fixture(scope="session")
def auth_token_other(auth_api):
    return auth_api.get_token(USER2_EMAIL, USER2_PASSWORD)


@pytest.fixture
def notes_client_other(auth_token_other):
    return NotesApi(token=auth_token_other)
