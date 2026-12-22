# Collector Bees

The **Collector Bees** series is organized by book and chapter. Titles and file paths are stored in [`book.json`](./book.json), and the compiled manuscript is [`collector_bees.md`](./collector_bees.md).

## Table of contents

### Book One: Bumble

- [Prologue](./bumble/00.md)
- [Chapter One](./bumble/01.md)
- [Chapter Two](./bumble/02.md)
- [Chapter Three](./bumble/03.md)
- [Chapter Four](./bumble/04.md)
- [Chapter Five](./bumble/05.md)
- [Chapter Six](./bumble/06.md)
- [Chapter Seven](./bumble/07.md)
- [Chapter Eight](./bumble/08.md)
- [Chapter Nine](./bumble/09.md)
- [Chapter Ten](./bumble/10.md)
- [Chapter Eleven](./bumble/11.md)

### Lore

- [Lore](./lore.md)

## Compiling

Run this from the repository root to combine every book and chapter back into the manuscript:

```sh
python3 compile.py
```

Lore is omitted by default. To append the root-level lore file, use:

```sh
python3 compile.py --show-lore
```

The script reads the series, book, chapter, output filename, and lore location from [`book.json`](./book.json).
