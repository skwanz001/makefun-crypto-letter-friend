"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Hey,

I know that hollow feeling: 3 a.m., phone lighting your face, thumb
refreshing a number that won't apologize, as if staring could undo it.

You are not foolish. You borrowed conviction from a loud room and
paid with real money. I've done exactly the same.

Keep one lesson: only risk an amount that lets you sleep. If a trade
steals your night, it's too big, whatever the coin promises. Small
enough to survive is how you stay long enough to learn.

This loss is tuition, not a verdict on you. Eat something, close the
app, and let tomorrow find you steadier. I'm here. One day we'll
laugh about that 3 a.m. refresh, wiser and still standing.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
