"""Module where program:
    1. Create Flashcard
    2. Delate Flashcard
    3. Store flashcrads in json file
    4. Export/ import flashcards from file"""
import json


class Flashcard:
    # class representing single flashcard
    def __init__(self, id, name, definition):
        self._id = id
        self._name = name
        self._definition = definition

    @classmethod
    def id(self):
        return self._id

    @classmethod
    def name(self):
        return self._name

    @classmethod
    def definition(self):
        return self._definition

    def __str__(self):
        return (f'Concept: {self.name}, definition: {self.definition},'
                f'flashcard id: {self.id}')


def read_cards_from_file():
    flashcards = []
    with open('cards.json', 'r') as filehandle:
        new_data = json.load(filehandle)
    for element in new_data:
        card = Flashcard(element['id'], element['name'], element['definition'])
        flashcards.append(card)
    return flashcards  # function returns array of flashcards to work with


def create_flashcard():
    pass


def delate_flashcard():
    pass


def export_flashcards():
    pass


def import_flashcards():
    pass


print(read_cards_from_file())
