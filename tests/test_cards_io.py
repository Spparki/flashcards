from cards_io_manager import read_cards_from_file
import pytest


def test_basic():
    flashcards = read_cards_from_file()
