import pytest
import json
import os
from cards_io_manager import Flashcard, write_to_json_file, read_cards_from_file, create_flashcard, delate_flashcard, export_flashcards, import_flashcards


def sample_flashcards():
    return [
        Flashcard("Python", "A programming language"),
        Flashcard("JSON", "Data format")
    ]


def temp_file(tmp_path):
    return tmp_path / "test_cards.json"


def test_create_flashcard(sample_flashcards, temp_file):
    write_to_json_file(sample_flashcards, temp_file)
    assert create_flashcard("Pytest", "Testing framework")
    flashcards = read_cards_from_file(temp_file)
    assert any(card.name == "Pytest" for card in flashcards)


def test_create_duplicate_flashcard(sample_flashcards, temp_file):
    write_to_json_file(sample_flashcards, temp_file)
    assert not create_flashcard("Python", "A different definition")


def test_delate_flashcard(sample_flashcards, temp_file):
    write_to_json_file(sample_flashcards, temp_file)
    assert delate_flashcard("Python") is True
    flashcards = read_cards_from_file(temp_file)
    assert all(card.name != "Python" for card in flashcards)


def test_delate_nonexistent_flashcard(sample_flashcards, temp_file):
    write_to_json_file(sample_flashcards, temp_file)
    result = delate_flashcard("Nonexistent")
    assert result == "NotFound"


def test_export_flashcards(sample_flashcards, temp_file):
    export_flashcards(temp_file, sample_flashcards)
    assert os.path.exists(temp_file)
    with open(temp_file, 'r') as file:
        data = json.load(file)
        assert len(data) == 2


def test_import_flashcards(sample_flashcards, temp_file):
    write_to_json_file(sample_flashcards, temp_file)
    new_flashcard = [Flashcard("Pytest", "Testing framework")]
    write_to_json_file(new_flashcard, "import_file.json")
    import_flashcards("import_file.json")
    imported_cards = read_cards_from_file()
    assert any(card.name == "Pytest" for card in imported_cards)
    os.remove("import_file.json")


def test_is_file_not_empty(temp_file):
    write_to_json_file([], temp_file)
    assert not read_cards_from_file(temp_file)
    write_to_json_file([Flashcard("Test", "Check")], temp_file)
    assert read_cards_from_file(temp_file)


def test_flashcard_initialization():
    card = Flashcard("Test", "This is a test")
    assert card.name == "Test"
    assert card.definition == "This is a test"


def test_flashcard_str_method():
    card = Flashcard("Test", "This is a test")
    assert str(card) == "Concept: Test, definition: This is a test"


def test_read_cards_from_empty_file(temp_file):
    write_to_json_file([], temp_file)
    flashcards = read_cards_from_file(temp_file)
    assert flashcards == []


def test_write_and_read_flashcards(temp_file):
    cards = [Flashcard("Test1", "Definition1"), Flashcard("Test2", "Definition2")]
    write_to_json_file(cards, temp_file)
    loaded_cards = read_cards_from_file(temp_file)
    assert len(loaded_cards) == 2
    assert loaded_cards[0].name == "Test1"
    assert loaded_cards[1].name == "Test2"
