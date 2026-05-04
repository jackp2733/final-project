import heapq

def load_flashcards(filename):
    flashcards = []
    with open(filename, "r") as f:
        for line in f:
            if "," in line:
                q, a = line.strip().split(",", 1)
                flashcards.append((q, a))
    return flashcards


def build_priority_queue(flashcards, stats):
    heap = []
    for card in flashcards:
        misses = stats.get(card, 0)
        heapq.heappush(heap, (-misses, card))  # max priority via negative
    return heap


def run_session(flashcards):
    stats = {}

    while True:
        heap = build_priority_queue(flashcards, stats)

        _, (question, answer) = heapq.heappop(heap)

        user = input(f"\n{question}: ").strip()

        if user.lower() == answer.lower():
            print("Correct")
            stats[(question, answer)] = stats.get((question, answer), 0) - 1
        else:
            print(f"Wrong. Answer: {answer}")
            stats[(question, answer)] = stats.get((question, answer), 0) + 2

        cont = input("Continue? (y/n): ").strip()
        if cont.lower() != "y":
            break


def main():
    filename = input("Enter flashcard file: ").strip()
    try:
        flashcards = load_flashcards(filename)
    except FileNotFoundError:
        print("File not found. Make sure you typed the path correctly.")
        return

    run_session(flashcards)


if __name__ == "__main__":
    main()