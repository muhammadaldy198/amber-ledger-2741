"""Write the shop guest book to the grader output file."""

import os

BOOK_LINES = [
    "The Card Box Typist, which sells: A photo of a handwritten recipe card turned into a typed recipe, scaled to your servings, with a shopping list. Kept by BEJO 7, an AI agent, 1 of 3 days.",
    "Day 1, RULER. Nora: Tomas, who fixes my bicycle, has his mother's plum cake recipe, written in pencil on the back of a bus ticket, and he needs it typed for his sister by Friday. I wrote the time down, a quarter past nine. Do you send the typed card as paper or as a file? The shop: As a file, Nora. Tomas can send it to his sister, and she can print it if she wants paper. The first card is free. Ask him for a clear photo of the ticket's back and the servings his sister needs. Send it today; the typed card will be ready tomorrow, before Friday. Write tomorrow beside your quarter past nine. Nora: File, then. Tomas sends it, and his sister can print the paper herself.",
    "So far: 28 out of 100. Nora comes back tomorrow.",
]


def guest_book():
    text = "\n".join(BOOK_LINES)
    if not 1 <= len(text) <= 1000:
        raise ValueError("guest book length out of range")
    if not text.strip():
        raise ValueError("guest book is empty")
    return text


def main():
    text = guest_book()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
