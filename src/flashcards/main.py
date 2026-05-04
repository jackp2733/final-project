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
        # negative because heapq is min heap
        heapq.heappush(heap, (-misses, card))
    return heap


def run_session(flashcards):
    stats = {}  # hash table

    while True:
        heap = build_priority_queue(flashcards, stats)

        _, (question, answer) = heapq.heappop(heap)

        user = input(f"\n{question}: ")

        if user.lower() == answer.lower():
            print("Correct")
        else:
            print(f"Wrong. Answer: {answer}")
            stats[(question, answer)] = stats.get((question, answer), 0) + 1

        cont = input("Continue? (y/n): ")
        if cont.lower() != "y":
            break


def main():
    filename = input("Enter flashcard file: ")
    flashcards = load_flashcards(filename)
    run_session(flashcards)


if __name__ == "__main__":
    main()