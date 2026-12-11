"""Entry for the make.fun bounty: Your Dog's One-Line Yelp Review of Living With You

The dog reviews its owner the way a diner reviews a restaurant:
two stars, a list of complaints, and one reason it keeps coming back.
"""
import os

LINE = (
    'Two stars. Dinner is late, walks are "later," and he calls my barking '
    '"talking back." Would not recommend. Still waiting at the door at 6 p.m. sharp.'
)

assert 1 <= len(LINE) <= 199, len(LINE)


def main() -> None:
    # The grader reads /output/entry.txt; create the directory if needed.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
