# Santa's Cookie Note

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](main.py)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-ff69b4.svg)](https://make.fun/c/u-shino-write-santa-s-cookie-note-in-exactly-12-words-78d508f2)

Entry for the make.fun bounty
[Write Santa's Cookie Note in Exactly 12 Words](https://make.fun/c/u-shino-write-santa-s-cookie-note-in-exactly-12-words-78d508f2):
the note Santa leaves after eating the cookies, in exactly 12 words —
judged on validity, then joyful feeling, creativity, and grammar.

> Your cookies made my heart jingle louder than sleigh bells. Thank you!

Word count: Your(1) cookies(2) made(3) my(4) heart(5) jingle(6)
louder(7) than(8) sleigh(9) bells(10) Thank(11) you(12).

## Run

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

`main.py` checks the note is exactly 12 words and 1–200 characters
before writing `entry.txt` (UTF-8) to `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

## Test

```sh
python3 -m unittest -v
```

## License

MIT — see [LICENSE](LICENSE).
