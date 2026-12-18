import pytest
import json

from api.auth_api import AuthApi
from api.notes_api import NotesApi
from utils.data_test import data_for_create_note, data_for_register


@pytest.fixture(scope="session")
def auth_token():
    client = AuthApi(token=None)
    email, password, username = data_for_register()

    reg = client.register(email, password, username)
    assert reg.status_code == 201, reg.text

    resp = client.login(email, password)
    assert resp.status_code == 200, resp.text
    return json.loads(resp.text)["token"]


@pytest.fixture
def notes_client(auth_token):
    return NotesApi(token=auth_token)


@pytest.fixture
def note_id(notes_client):
    title, content = data_for_create_note()

    resp = notes_client.create_note(title, content)
    assert resp.status_code in (200, 201), resp.text

    notes = json.loads(notes_client.get_notes().text)
    note = next((n for n in notes if n["title"] == title), None)
    assert note, f"Заметка {title} не найдена"

    return note["id"]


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


@pytest.fixture(scope="session")
def auth_token_other():
    client = AuthApi(token=None)
    email, password, username = data_for_register()

    reg = client.register(email, password, username)
    assert reg.status_code == 201, reg.text

    resp = client.login(email, password)
    assert resp.status_code == 200, resp.text
    return json.loads(resp.text)["token"]


@pytest.fixture
def notes_client_other(auth_token_other):
    return NotesApi(token=auth_token_other)


@pytest.fixture
def note_id_other(notes_client_other):
    title, content = data_for_create_note()

    resp = notes_client_other.create_note(title, content)
    assert resp.status_code in (200, 201), resp.text

    notes = json.loads(notes_client_other.get_notes().text)
    note = next((n for n in notes if n["title"] == title), None)
    assert note, f"Заметка {title} не найдена"

    return note["id"]


@pytest.fixture
def teardown_note_other(notes_client_other):
    list_id = []
    yield list_id
    for i in list_id:
        notes_client_other.delete_note(i)


@pytest.fixture
def setup_teardown_note_other(note_id_other, teardown_note_other):
    yield note_id_other
    teardown_note_other.append(note_id_other)
