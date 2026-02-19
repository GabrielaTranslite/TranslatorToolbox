import sys
import os

# Próba importu biblioteki. Jeśli jej nie ma, skrypt poinstruuje co zrobić.
try:
    from llama_cpp import Llama
except ImportError:
    print("Błąd: Nie znaleziono biblioteki llama-cpp-python.")
    print("Zainstaluj ją komendą: pip install llama-cpp-python")
    sys.exit(1)

# --- KONFIGURACJA ---
# Tutaj trzeba podać dokładną ścieżkę do pobranego modelu .gguf na dysku
MODEL_PATH = "TranslatorToolbox/bielik-7b-instruct-v0.1.Q4_K_M.gguf"

# Lista terminów do przetworzenia (na razie w formie listy, w kolejnym kroku do rozszerzenia o wczytywanie z pliku)
INPUT_TERMS = [
    "Kostur Skruchy", "punkty życia", "wytrzymałość", "karabin maszynowy", "Algieria", "Gwinea Bissau", "Katar", "Liban", "Mali", "Niger", "Oman", "Paragwaj", "Senegal",
    "Korea Południowa", "Madagaskar"
]


def load_model():
    """Ładowanie modelu do pamięci."""
    if not os.path.exists(MODEL_PATH):
        print(f"Błąd: Nie znaleziono pliku modelu pod ścieżką: {MODEL_PATH}")
        sys.exit(1)

    print("Ładowanie modelu Bielik... (to może chwilę potrwać)")

    # n_ctx=2048 - wielkość "pamięci" krótkotrwałej modelu
    # n_gpu_layers=-1 - wykorzystanie karty graficznej.
    # Jeśli nie masz karty graficznej, zmień na n_gpu_layers=0
    return Llama(
        model_path=MODEL_PATH,
        n_ctx=2048,
        n_gpu_layers=-1,
        verbose=False
    )


def create_prompt(term):
    """Tworzy instrukcję dla modelu z przykładami (few-shot)."""

    system_instruction = (
        "Jesteś ekspertem morfologii języka polskiego. Twoim zadaniem jest analiza podanego słowa lub terminu wielowyrazowego "
        "i wstawienie separatora oddzielającego temat fleksyjny od końcówki. "
        "Postępuj ściśle według poniższych zasad:\n"
        "1. Przeanalizuj odmianę słowa, uwzględniając wszystkie formy fleksyjne (odmiany przez przypadki, liczby, rodzaje itp.).\n"
        "2. Jeśli słowo odmienia się tylko przez dodawanie końcówek do niezmiennego tematu, dodaj na końcu symbol '*'. "
        "   Dotyczy to każdego słowa w terminie wielowyrazowym, które spełnia ten warunek.\n"
        "3. Jeśli w temacie słowa zachodzą jakiekolwiek oboczności (zmiany samogłosek, spółgłosek, zaniki samogłosek) "
        "   lub końcówka 'zjada' część słowa podstawowego, wstaw symbol '|' w miejscu, gdzie kończy się stała część tematu. "
        "   Dotyczy to każdego słowa w terminie wielowyrazowym, które spełnia ten warunek. Nie wstawiaj wielu symboli '|' w długich słowach. Każde słowo może mieć tylko jeden taki symbol.\n"
        "4. Odpowiedz TYLKO przetworzonym słowem lub terminem, zachowując oryginalny układ wyrazów i spacje, bez wyjaśnień i dodatkowych znaków."
        "5. W każdym słowie może pojawić się tylko jeden symbol * lub |. Nigdy więcej niż jeden."
        "6. Symbol | wskazuje punkt podziału między tematem a końcówką, gdzie temat ulega zmianie."
    )

    examples = """
    Słowo: miecz świetlny
    Wynik: miecz* świetln|y

    Słowo: szkoła
    Wynik: szkoł|a

    Słowo: pies
    Wynik: ps|ies

    Słowo: okno
    Wynik: okn|o

    Słowo: komputer
    Wynik: komputer*

    Słowo: Zielona Góra
    Wynik: Zielon|a Gór|a

    Słowo: Rzeczpospolita Polska
    Wynik: Rzeczpospolit|a Polsk|a

    Słowo: Aleksander
    Wynik: Aleksand|er

    Słowo: laptop
    Wynik: laptop*

    Słowo: długość
    Wynik: długoś|ć

    """

    return f"{system_instruction}\n\n{examples}\n\nSłowo: {term}\nWynik:"


def process_term(llm, term):
    """Wysyła zapytanie do modelu i czyści odpowiedź."""
    prompt = create_prompt(term)

    output = llm(
        prompt,
        max_tokens=15,  # Odpowiedź ma być krótka
        stop=["\n", "Słowo:"],  # Zatrzymaj generowania, gdy model chce pisać dalej
        temperature=0.1,  # Niska temperatura = większa precyzja
        echo=False
    )

    result_text = output['choices'][0]['text'].strip()
    return result_text


# --- GŁÓWNA CZĘŚĆ PROGRAMU ---
if __name__ == "__main__":
    # 1. Załadowanie modelu
    llm = load_model()

    print("\nRozpoczynam analizę terminów...\n")
    print(f"{'ORYGINAŁ':<15} | {'WYNIK Z BAZY'}")
    print("-" * 40)

    results = []

    # 2. Przetwarzanie pętli
    for term in INPUT_TERMS:
        try:
            processed = process_term(llm, term)
            print(f"{term:<15} | {processed}")
            results.append(f"{term};{processed}")  # Format do CSV
        except Exception as e:
            print(f"{term:<15} | BŁĄD: {e}")

    # 3. Zapis do pliku, na razie txt, docelowo zmiana na format CSV do importu do MemoQ
    with open("wyniki_terminow.txt", "w", encoding="utf-8") as f:
        for line in results:
            f.write(line + "\n")

    print("\nGotowe! Wyniki zapisano w pliku 'wyniki_terminow.txt'.")
