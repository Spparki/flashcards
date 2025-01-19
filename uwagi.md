# Uwagi (bez szczególnej kolejności)
- całkowicie zły plik requirements.txt; zawiera standardowe biblioteki Pythona, na dodatek nie zawiera wersji użytych bibliotek; wystarczyło zrobić `pip freeze > requirements.txt`
- w Pana testach wywołujących metodę `show_stat` generowane są wykresy, które użytkownik musi zamknąć manualnie, żeby testy zakończyły działanie - tak nie powinno być, testy nie powinny wymagać jakiejkolwiek interakcji użytkownika
- patrząc z czysto praktycznego punktu widzenia - dobrze by było mieć możliwość zakończenia działania programu z dowolnego poziomu
- bardzo brakuje mi zapewnionej przez Pana bazy fiszek
- przy tworzeniu fiszki nie bardzo wiadomo o co chodzi, czym jest concept, a czym jest definition
- Pana testy zapisują fiszki do pliku cards.json, który, jak rozumiem, ma być główną bazą danych fiszek; dodatkowo, przy uruchomieniu testów plik cards.json jest tworzony od nowa, przez co stworzona przez nas dotychczas baza przestaje istnieć
- przy usuwaniu fiszek dobrze by było mieć możliwość sprawdzenia jakie fiszki mamy w bazie i możemy je usunąć
- przy teście trochę brakuje mi możliwości przechodzenia pomiędzy kolejnymi pytaniami; teraz jesteśmy zmuszeni odpowiadać na obecnie wyświetlone pytanie
- przy teście brakuje mi warunku stopu, tj. jeśli np. użytkownik odpowie 3 razy źle na daną fiszkę, to już uznajemy ją za całkowicie niezaliczoną; teraz wpadamy trochę w nieskończoną pętlę
- pokusiłbym się o dodanie do programu jakieś instrukcji (oprócz tego, co jest w readme)
- w `README.md` powinny się też znaleźć informacje techniczne co do uruchomienia skryptu, instalacji niezbędnych bibliotek itp.
- warto by było dodać też rozróżnienie między językami fiszek; teraz tego elementu nie ma w ogóle
- dodatkowym usprawnieniem byłoby dodanie użytkowników, tak, żeby statystyki również mogły być zapisywane
- Pana dokumentacja nie jest zgodna z konwencją Pythona. Przeskakuje Pan w niej również pomiędzy polskim, a angielskim; proszę zerknąć na `https://www.geeksforgeeks.org/python-docstrings/`
- ma Pan trochę literówek
- funkcja `read_cards_from_file` w obsłudze błędów zwraca 1 lub 2, czemu? powinna po prostu podnosić błąd
- trochę nie rozumiem opisu funkcji `create_flashcard` - gdzie tam jest obsługa polskich znaków; dodatkowo przy tworzeniu fiszki wczytujemy dane z pliku (który z góry jest zdefiniowany jako `cards.json`), apotem fiszka jest zapisywana znów do tego pliku; to zdecydowanie powinno być rozdzielone, tym bardziej, że jak wcześniej wspominałem, plik `cards.json` jest nadpisywany po każdym uruchomieniu testów
- to jest drobna uwaga, o której nie mówiliśmy na zajęciach, ale powinno się trzymać konwencji, że funkcja zawsze zwraca ten sam typ, a nie raz bool'a, raz int'a itp.
- nie wiem, czy dobrze rozumiem, ale Pana funkcja `export_flashcards` najpierw wczytuje dane z pliku json, żeby zapisać je do innego jsona? taki eksport trochę nie ma sensu, to jest tak naprawdę skopiowanie pliku; dodatkowo funkcja używa domyślnej wartości zwracanej przez funkcję, tak nie powinno się robić (na co zresztą wskazuje linter)
- w `import_flashcards` importuje Pan tak naprawdę z dwóch plików, co jest niezgodne z założeniem funkcji
- niektóre z nazw są zbyt enigmatyczne, jak np. `creating_script`
- część Pana funkcji w `flashcards.py` jest znacznie za długa, np. `test_module`, czy też sam `main`; tutaj zdecydowanie brzydałby się podział na mniejsze funkcje, a najlepiej zastosowanie podejścia obiektowego

# Ocena
Praca jest solidna, ale ma trochę mankamentów. Do głownych należą zbyt rozwleczony kod w głównym skrypcie, zagmatwane działanie z zapisem i wczytaniem pliku `cards.json`, skąpa i niezgodna z konwencją dokumentacja oraz problem z plikiem `requirements.txt`. Ocena:

- Poprawność działania, uzyskana funkcjonalność **5/6**
- Jakość kodu, struktura projektu, organizacja kodu **6/7**
- Testy jednoskowe **3/3**
- Dokumentacja **1/2**

# Razem **15/18**
