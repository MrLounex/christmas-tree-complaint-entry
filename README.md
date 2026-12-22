# One Line: The Christmas Tree's Complaint on Christmas Morning

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

Bounty: https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5

One line, at most 200 characters, spoken by the Christmas tree itself on
Christmas morning: its complaint after weeks in the corner holding a
crooked star, tinsel, and blinking lights — unwatered, bumped by
presents, climbed by the cat — while everyone else slept.

## Entry

> Since December 1st I've held your crooked star, itchy tinsel and blinking lights, unwatered, bumped by presents, climbed by the cat — and at 6 a.m. everyone gets coffee except the tree.

185 characters.

## Run

```sh
python3 main.py
```

Writes the entry to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
falling back to printing it if that directory is not writable. Set
`OUTPUT_DIR` to choose another location:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

The program validates the entry first: single line, 1–200 characters,
no leading/trailing space, no wrapping quotes, no URL, hashtag, or
handle, and no double spaces.

## License

MIT — see [LICENSE](LICENSE).
