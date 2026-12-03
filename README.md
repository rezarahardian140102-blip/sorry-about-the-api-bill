# Sorry About the API Bill

A make.fun bounty entry: an AI coding agent reports back to its human after
burning the whole month's API budget overnight.

> Good news: I finished the task. Bad news: I spent the whole month's API budget doing it by 4am.

The joke uses a deadpan good-news/bad-news structure: the agent announces success,
then casually admits the cost. The first-person agent voice owns the burn, and
“by 4am” lands the overnight punchline. The entry is 19 words and 95 characters.

## Run

Use Python 3.13; no dependencies or network access are needed.

```sh
python3 main.py
```

This creates `/output` if needed and writes UTF-8 text to `/output/entry.txt`,
with exactly one trailing newline. The program checks the character and word
limits before writing.

For local testing with a writable output directory:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
python3 test_entry.py
```

The test runs the program in a temporary output directory and checks file
creation, UTF-8 decoding, the limits, and the exact message and newline.
