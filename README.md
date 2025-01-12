FLASHCARDS - bazowa wersja aplikacji z elektroniczną wersją fiszek do nauki np. języków obcych. 

Aplikacja, która ułatwia naukę języków obcych, inspirowana komercyjnie dostępną aplikacją Quizlet. 
Posiada szereg funkcjonalności:
1) Tworzenie i usuwanie fiszek
2) Eksportowanie i importowanie fiszek z plików dostepnych lokalnie w pamięci komputera
3) Wykonywanie testów z dowolnie wybranych partii materiału
4) Planowanie powtórek (na podstawie krzywej zapominania)
5) Wyświetlanie statystyk dotyczących poszczególnych testów i korzystania z aplikacji. 

STRUKTURA PLIKÓW:
1) flashcards.py - plik zawierający główny interfejs aplikacji, jak i jej podstawowe funkcje
2) cards_io_manager.py - plik zawierający funkcje odpowiadające za pracę na pliku .json będącym bazą fiszek programu
3) stat_manager.py - plik zbierający dane o poszczególnych testach, zawierający funkcje wyświetlające wykresy
4) test_flashcards.py - plik zawierający testy jednostkowe do kluczowych funckji programu 
5) README.md - opis aplikacji
6) requirements.txt - plik zawierający listę wymaganych bibliotek do uruchomienia aplikacji
7) cards.json - plik z bazą danych fiszek aplikacji

Informacje co do szczegółów działania konkretnych funkcji znajdują się w komentarzach do kodu źródłowego.

PROBLEMY I PRZEMYŚlENIA:
- Na początku (można to prześledzić w pierwszych commitach na git-cie) funckja operowała na liście krotek, reprezentującej poszczególne fiszki, dopiero później zdecydowałem się zmienić to na podeście obiektowe, co znacznie ułatwiło pracę na dostępnej bazie fiszek i ustrukturyzowanie ich. Zaimplementowałem również funckję formatting_flashcards(), która z listy obiektów klasy Flashcards tworzyła krotkę postaci (słówko, definicja).

- Jednym z głównych problemów funkcji odpowiadających za import i eksport fiszek (w module cards_io_manager.py) było nadpisywanie już istniejących fiszek, lub usuwanie fiszek, które nigdy nie istniały. W celu sprawdzenia, czy eksport został poprawnie wykonany zaimplementowałem funckję is_file_empty, która w razie potrzeby usuwa plik, do którego nic nie zapisało się ze względu na błąd w imporcie. Uniknąłem w ten sposób tworzenia wielu pustych plików, powstałych w wyniku błędnego, niepełnego eksportu fiszek.

- Najbardziej czasochłonnym wyzwaniem było zaprojektowanie spójnego interfejsu tekstowego w terminalu. Skupiłem się na tym, żeby zminimalizować ryzyko zagonienia użytkownika w ślepy punkt, tzn. żeby miał możliwość powrotu z opcji, którą wybrał np. przez pomyłkę i nie musiał chociażby kończyć całego długiego tesktu. Wymagało to zastosowania wielu pętli while z przerwaniami w odpowiednich punktach. 

- Za bardzo pomocne uważam zaimplementowanie funkcji continuing_script() która jest uruchamiana w prawie każdym przypadku po wyświetleniu "Press any key to continue". Myślę, że dzięki temu cała aplikacja jest przyjemniejsza w obsłudze i znacznie łatwiejsza do kontrolowania przez użytkownika. 

- Istotnym problemem na jaki natrafiłem, było zmuszenie terminala, by nie wyświetlał przycisków sterujących (tych, które użytkownik przyciska na klawiaturze, aby wybrać konkretną opcję). Zastosowanie w tym przypadku funckji echo() i noecho() wymagało sporo staranności, aby aplikacja 'zbierała' i wyświetlała znaki na klawiaturze wtedy, gdy jest to niezbędne, a w innych przypadkach jedynie reagowała na kliknięcie. Aplikacja jest również odporna na wprowadzanie przycisków nieprzewidzianych do wybrania żadnej z opcji. 

- Jednym z ciekawszych błędów na które natrafiłem, był nagły problem z wyświetlaniem niektórych fiszek na ekranie terminala. Po zmianie kodowania terminala, czcionki i odpowiednim kodowaniu wprowadzanych przez użytkownika znaków okazało się, że okno terminala, na którym ma on coś wyświetlić było po prostu za małe. Wystarczyło po prostu powiększyć okienko terminala. To zwróciło moją uwagę na poważny problem programu, więc od wtedy zamiast przy priorytetyzowaniu fiszek program wyświetla fiszki w grupach po trzy, a nie pojedynczo jak wcześniej. 

- W oparciu o zasugerowany artykuł oraz własne doświadczenie z nauki języków obcych, ustawiłem schemat powtórek w oparciu o skuteczność pierwszego testu. W zależności od procenta poprawnych odpowiedzi w pierwszym teście wybranych fiszek program sugeruje nam, abyśmy przećwiczyli ten sam zestaw jeszcze tego samego dnia, za 3 lub 5 lub 7 dni. 

- Testy odbywają się w systemie podpatrzonym we wspomnianej aplikacji Quizlet. Najpierw program odpytuje nas z każdej wybranej fiszki, a następnie w kolejnych rundach odpytuje z tych, na które odpiwiedzieliśmy błędnie. Test kończy się, gdy użytkownik poprawnie odpowie na ostatnią fiszkę. 

UWAGI:
- Po wyświetleniu interesującego nas wykresu, program cofa nas do menu głównego. 
- Gdy zdecydujemy się omyłkowo na spriorytetyzowanie fiszek musimy wybrać choć jedną i zakończyć test przyciskiem B, po wyświetleniu odpowiedniego komunikatu. Ze względu na wspomniane funkcje echo() i noecho() nie zrobiłem tego z poziomu interfejsu priorytetyzacji. 
- Plik cards.json uzupełnia się sam, nie zalecam jego zmiany, chyba że wykasowanie wszystkich fiszek 
- Do plików, do lub z których importujemy musimy podać ścieżkę bezwzględną, gdy nie znajdują się w tym samym folderze co aplikacja.

AUTOR: Jakub Bałenkowski