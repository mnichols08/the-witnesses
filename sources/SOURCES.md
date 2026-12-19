# Source texts

Every scripture quote in `chapters/` is checked word for word against these files.

## KJV (King James Version, 1769 text)

Public domain in the United States. One JSON file per book, from [aruljohn/Bible-kjv](https://github.com/aruljohn/Bible-kjv). Every verse was compared with a second independent copy, [thiagobodruk/bible](https://github.com/thiagobodruk/bible) `en_kjv.json`, ignoring punctuation and letter case.

All 39 books of the Old Testament: 23145 verses, of which 114 differ between the two copies. The differences are mostly older spellings (*throughly*, *day time*) and marginal notes that the second copy runs into the text. Those verses are listed in `kjv/disputed.json`. The checker refuses a scripture quote from a listed verse until someone checks it against a printed KJV and removes it from the list.

| Book | Chapters | Verses | Verses that differ |
| --- | --- | --- | --- |
| Genesis | 50 | 1533 | 9 |
| Exodus | 40 | 1213 | 7 |
| Leviticus | 27 | 859 | 2 |
| Numbers | 36 | 1288 | 3 |
| Deuteronomy | 34 | 959 | 3 |
| Joshua | 24 | 658 | 8 |
| Judges | 21 | 618 | 2 |
| Ruth | 4 | 85 | 0 |
| 1 Samuel | 31 | 810 | 4 |
| 2 Samuel | 24 | 695 | 5 |
| 1 Kings | 22 | 816 | 3 |
| 2 Kings | 25 | 719 | 3 |
| 1 Chronicles | 29 | 942 | 11 |
| 2 Chronicles | 36 | 822 | 5 |
| Ezra | 10 | 280 | 3 |
| Nehemiah | 13 | 406 | 1 |
| Esther | 10 | 167 | 0 |
| Job | 42 | 1070 | 3 |
| Psalms | 150 | 2461 | 9 |
| Proverbs | 31 | 915 | 1 |
| Ecclesiastes | 12 | 222 | 1 |
| Song of Solomon | 8 | 117 | 0 |
| Isaiah | 66 | 1292 | 8 |
| Jeremiah | 52 | 1364 | 7 |
| Lamentations | 5 | 154 | 0 |
| Ezekiel | 48 | 1273 | 4 |
| Daniel | 12 | 357 | 0 |
| Hosea | 14 | 197 | 0 |
| Joel | 3 | 73 | 3 |
| Amos | 9 | 146 | 2 |
| Obadiah | 1 | 21 | 0 |
| Jonah | 4 | 48 | 2 |
| Micah | 7 | 105 | 0 |
| Nahum | 3 | 47 | 2 |
| Habakkuk | 3 | 56 | 0 |
| Zephaniah | 3 | 53 | 2 |
| Haggai | 2 | 38 | 0 |
| Zechariah | 14 | 211 | 1 |
| Malachi | 4 | 55 | 0 |

## Planned

- JPS 1917 (Jewish Publication Society), public domain, for side-by-side English.
- Westminster Leningrad Codex, public domain, for the Hebrew text.
