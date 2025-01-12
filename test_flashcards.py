import pytest
import json
import os
from cards_io_manager import Flashcard, write_to_json_file, read_cards_from_file, create_flashcard, delate_flashcard, export_flashcards, import_flashcards
from stat_manager import Tests
from matplotlib import pyplot as plt


@pytest.fixture
def sample_flashcards():
    return [
        Flashcard("Python", "A programming language"),
        Flashcard("JSON", "Data format")
    ]


@pytest.fixture
def temp_file(tmp_path):
    return ("cards.json")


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


@pytest.fixture
def sample_data():
    testing_material = ["Card1", "Card2", "Card3"]
    attempts_per_card = {"Card1": 3, "Card2": 5, "Card3": 2}
    accuracy_per_round = {1: 60, 2: 80, 3: 90}
    time_taken = 180  # 3 minutes in seconds
    return testing_material, attempts_per_card, accuracy_per_round, time_taken

# Test inicjalizacji klasy


def test_material_initialization(sample_data):
    testing_material, _, _, _ = sample_data
    test_instance = Tests(*sample_data)
    assert test_instance._material == testing_material


def test_stat_initialization(sample_data):
    _, attempts_per_card, _, _ = sample_data
    test_instance = Tests(*sample_data)
    assert test_instance._stat == attempts_per_card


def test_acc_initialization(sample_data):
    _, _, accuracy_per_round, _ = sample_data
    test_instance = Tests(*sample_data)
    assert test_instance._acc == accuracy_per_round


def test_time_initialization(sample_data):
    _, _, _, time_taken = sample_data
    test_instance = Tests(*sample_data)
    assert test_instance._time == time_taken


# Test metody show_time
def test_show_time(sample_data, capsys):
    test_instance = Tests(*sample_data)

    class MockScreen:
        def addstr(self, text):
            print(text)

    mock_screen = MockScreen()
    test_instance.show_time(mock_screen)
    captured = capsys.readouterr()
    assert "Test time: 3 minutes, 0 seconds." in captured.out


# Test metody show_accuracy
@pytest.mark.mpl_image_compare
def test_show_accuracy(sample_data):
    test_instance = Tests(*sample_data)
    test_instance.show_accuracy(1)
    plt.close()


# Test metody show_stat
@pytest.mark.mpl_image_compare
def test_show_stat(sample_data):
    test_instance = Tests(*sample_data)
    test_instance.show_stat(1)
    plt.close()
