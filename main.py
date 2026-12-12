from collections.abc import Iterable, Iterator


class Plansza:
    def __init__(self, pozycje: tuple[int, ...] | list[int] = (), rozmiar: int = 8) -> None:
        self.pozycje: tuple[int, ...] = tuple(pozycje)
        self.rozmiar: int = max(rozmiar, len(self.pozycje))
        self._indeks_iteracji: int = 0

    def __len__(self) -> int:
        return len(self.pozycje)

    def __str__(self) -> str:
        naglowek = "    " + " ".join(str(k) for k in range(self.rozmiar))
        wiersze: list[str] = [naglowek]
        for w in range(self.rozmiar):
            kol_krolowej = self.pozycje[w] if w < len(self.pozycje) else None
            pola = " ".join("Q" if k == kol_krolowej else "." for k in range(self.rozmiar))
            wiersze.append(f"{w}:  {pola}")
        stan = "OK" if self.czy_poprawne_rozmieszczenie() else "KONFLIKT"
        wiersze.append(f"Pozycje: {self.pozycje} | Królowe: {len(self)} | Stan: {stan}")
        return "\n".join(wiersze)

    def __iter__(self) -> Iterator[tuple[int, int]]:
        self._indeks_iteracji = 0
        return self

    def __next__(self) -> tuple[int, int]:
        if self._indeks_iteracji >= len(self.pozycje):
            raise StopIteration
        wiersz = self._indeks_iteracji
        kolumna = self.pozycje[wiersz]
        self._indeks_iteracji += 1
        return (wiersz, kolumna)

    def czy_bezpieczna_nowa_krolowa(self, kolumna: int) -> bool:
        nowy_wiersz = len(self.pozycje)
        for wiersz, zajeta_kolumna in enumerate(self.pozycje):
            if zajeta_kolumna == kolumna:
                return False
            if abs(nowy_wiersz - wiersz) == abs(kolumna - zajeta_kolumna):
                return False
        return True

    def czy_poprawne_rozmieszczenie(self) -> bool:
        for i in range(len(self.pozycje)):
            for j in range(i + 1, len(self.pozycje)):
                w1, k1 = i, self.pozycje[i]
                w2, k2 = j, self.pozycje[j]
                if k1 == k2 or abs(w1 - w2) == abs(k1 - k2):
                    return False
        return True

    def z_nowa_krolowa(self, kolumna: int) -> "Plansza":
        return Plansza(self.pozycje + (kolumna,), rozmiar=self.rozmiar)


def wczytaj_pozycje() -> tuple[int, ...] | None:
    tekst = input("Podaj kolumny królowych po przecinku (np. 1, 3, 0, 2 lub Enter dla pustej): ").strip()
    if tekst == "":
        return ()
    try:
        return tuple(int(element.strip()) for element in tekst.split(","))
    except ValueError:
        print("Niepoprawny format. Podaj liczby całkowite oddzielone przecinkami.")
        return None


def wykonaj_przypadki_testowe() -> None:
    print("\n--- 1. Pusta plansza ---")
    pusta = Plansza()
    print(pusta)

    print("\n--- 2. Rozmieszczenie bez konfliktów ---")
    poprawna = Plansza((1, 3, 0, 2))
    print(poprawna)

    print("\n--- 3. Konflikt w kolumnie ---")
    konflikt_kol = Plansza((1, 1))
    print(konflikt_kol)

    print("\n--- 4. Konflikt na przekątnej ---")
    konflikt_przek = Plansza((0, 1))
    print(konflikt_przek)

    print("\n--- 5. Bezpieczeństwo kolejnej królowej ---")
    print("Kolumna 4:", poprawna.czy_bezpieczna_nowa_krolowa(4))
    print("Kolumna 1:", poprawna.czy_bezpieczna_nowa_krolowa(1))

    print("\n--- 6. Iteracja ---")
    print("Iterable:", isinstance(poprawna, Iterable))
    print("Iterator:", isinstance(poprawna, Iterator))
    it = iter(poprawna)
    while True:
        try:
            print("next():", next(it))
        except StopIteration:
            print("next(): StopIteration")
            break


def main() -> None:
    while True:
        print("\n1 - ustaw królowe")
        print("2 - wykonaj przypadki testowe")
        print("3 - zakończ")

        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            pozycje = wczytaj_pozycje()
            if pozycje is not None:
                print()
                print(Plansza(pozycje=pozycje))
        elif wybor == "2":
            wykonaj_przypadki_testowe()
        elif wybor == "3":
            break
        else:
            print("Niepoprawny wybór.")


if __name__ == "__main__":
    main()