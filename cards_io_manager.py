"""Module where program:
    1. Create Flashcard
    2. Delate Flashcard
    3. Store flashcrads in json file
    4. Export/ import flashcards from file
    SCRIPT NEEDS TO BE TESTED"""
import json


class Flashcard:
    # class representing single flashcard
    def __init__(self, name, definition):
        self._name = name
        self._definition = definition

    @property
    def name(self):
        return self._name

    @property
    def definition(self):
        return self._definition

    def __str__(self):
        return (f'Concept: {self.name}, definition: {self.definition},'
                f'flashcard id: {self.id}')


def write_to_json_file(array_of_cards, file_name="cards.json"):
    # function gets array [("name", "definition")...] format
    # and loads it to json file (flashcards base)
    formatted_array = formatting_flashcards(array_of_cards)
    with open(file_name, 'w') as fh:
        interim_array = []
        for token in formatted_array:
            interim_dict = {
                "name": token[0],
                "definition": token[1]
            }
            interim_array.append(interim_dict)
        json.dump(interim_array, fh, indent=4)


def read_cards_from_file(file_name="cards.json"):
    flashcards = []
    try:
        with open(file_name, 'r') as filehandle:
            new_data = json.load(filehandle)
    except FileNotFoundError:
        return 1
    except json.decoder.JSONDecodeError:
        return 2
    for element in new_data:
        card = Flashcard(element['name'], element['definition'])
        flashcards.append(card)
    return flashcards
    # function returns array of flashcards (instances of a class) to work with


def formatting_flashcards(data_array):
    # funkcja przyjmuje liste obiektów klasy Flashcard
    # i tworzy liste krotek [(name, definition)..]
    flashcards_formatted = []
    for card in data_array:
        card_repr = (card.name, card.definition)
        flashcards_formatted.append(card_repr)
    return flashcards_formatted


def create_flashcard(name, definition):
    # obsługa polskich znaków w pliku json
    flashcards = read_cards_from_file()
    for token in flashcards:
        if token.name == name:
            return False
    new_flashcard = Flashcard(name, definition)
    flashcards.append(new_flashcard)
    write_to_json_file(flashcards)
    return True
# funkcja działa, wprowadzony mechanizm wychwytujący powtórzenia


def delate_flashcard(name):
    """Funkcja usuwająca fiszkę z podanym pojęciem"""
    # rozważony przypadek, gdy ktoś chce usunąć nieistniejącą fiszke
    flashcards = read_cards_from_file()
    new_flashcards = []
    for token in flashcards:
        if token.name != name:
            # pracujemy na nowej liście, by uniknąć błędów iteracji
            new_flashcards.append(token)
    if flashcards == new_flashcards:
        return ("NotFound")
    else:
        write_to_json_file(new_flashcards)
        return True


def export_flashcards(file_to_export, cards=read_cards_from_file()):
    # funkcja eskportuje fiszki
    # jako wejście oczekuje nazwę pliku json w jakim zapisze fiszki
    write_to_json_file(cards, file_to_export)


def import_flashcards(file_to_import):
    # funkcja importuje fiszki i dodaje je do istniejącej już roboczej bazy
    # programu
    if type(read_cards_from_file(file_to_import)) != list:
        return read_cards_from_file(file_to_import)
    existing_cards = read_cards_from_file()
    new_cards = read_cards_from_file(file_to_import)
    existing_names = []
    for card in existing_cards:
        existing_names.append(card.name)
    for new_card in new_cards:
        if not (new_card.name in existing_names):
            existing_cards.append(new_card)
    write_to_json_file(existing_cards)


def is_file_not_empty(path):
    with open(path, 'r') as fh:
        data = json.load(fh)
        if data:
            return True
        else:
            return False
