"""Working module of flashcards programm
    resposible for collecting and showing
    basic statistics about using the programm"""
from matplotlib import pyplot as plt


class Tests:
    def __init__(self, testing_material, stat_dict, accuracy_dict, time):
        self._material = testing_material
        self._stat = stat_dict
        # słownik przechowujący ilość prób na każdą fiszkę
        self._acc = accuracy_dict
        # słownik przechowujący procent skuteczności w danym obrocie
        self._time = time
        # zmienna przechowująca ile trwał poszczególny test

    def show_time(self, stdscr):
        # funkcja wypisuje raport odnośnie czasu
        minutes = int(self._time // 60)
        seconds = int(self._time % 60)
        stdscr.addstr(f"Test time: {minutes} minutes, "
                      f"{seconds} seconds.\n")

    def show_accuracy(self, num):
        # funkcja wyświetla wykres skuteczności w pojedynczym teście
        keys = self._acc.keys()
        values = self._acc.values()
        plt.plot(keys, values, label='Accuracy')
        plt.legend()
        plt.title(label=f'Test {num}')
        plt.show()

    def show_stat(self, num):
        # wyświetla ile prób na dane hasło zostało wykonanych
        keys = self._stat.keys()
        values = self._stat.values()
        plt.bar(keys, values, label='Attempts')
        plt.xticks(rotation=45)
        plt.legend()
        plt.title(label=f"Test {num}")
        plt.show()
