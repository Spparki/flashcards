"""Module where program:
    1. Create Flashcard
    2. Delate Flashcard
    3. Store flashcrads in json file
    4. Export/ import flashcards from file"""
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


def write_to_json_file(formatted_array):
    # function gets array [("name", "definition")...] format
    # and loads it to json file (flashcards base)
    with open('cards.json', 'w') as fh:
        interim_array = []
        for token in formatted_array:
            interim_dict = {
                "name": token[0],
                "definition": token[1]
            }
            interim_array.append(interim_dict)
        json.dump(interim_array, fh, indent=4)


def read_cards_from_file():
    flashcards = []
    with open('cards.json', 'r') as filehandle:
        new_data = json.load(filehandle)
    for element in new_data:
        card = Flashcard(element['name'], element['definition'])
        card_repr = (card.name, card.definition)
        flashcards.append(card_repr)
    return flashcards  # function returns array of flashcards to work with


def create_flashcard(name, definition):
    flashcards = read_cards_from_file()
    for token in flashcards:
        if token[0] == name:
            return False
    new_flashcard = Flashcard(name, definition)
    flashcards.append((new_flashcard.name, new_flashcard.definition))
    write_to_json_file(flashcards)
# funkcja działa,wprowadzony mechanizm wychwytujący powtórzenia
# pomyśleć nad osobną funkcją do zapisywania w json


def delate_flashcard(name):
    # rozważyć przypadek, gdy ktoś chce usunąć nieistniejącą fiszke
    flashcards = read_cards_from_file()
    new_flashcards = []
    for token in flashcards:
        if token[0] != name:
            new_flashcards.append(token)
    if flashcards == new_flashcards:
        return ("NotFound")
    write_to_json_file(new_flashcards)


def export_flashcards():
    pass


def import_flashcards():
    pass


print(read_cards_from_file())
create_flashcard("finger", "palec")
print(read_cards_from_file())
delate_flashcard("finger")
print(read_cards_from_file())
