import pytest
import json

from api.notes_api import NotesApi
from utils.data_test import data_for_create_note
from utils.config import API_TOKEN


# Можно сделать потом для автообновления токена
# @pytest.fixture(scope="session")
# def auth_token():
#     resp = AuthApi().login(...)
#     return resp.json()["token"]

@pytest.fixture
def notes_client():
    return NotesApi(token=API_TOKEN)


# метод без .json() потому что с ним тест бесконечно долго крутится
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
