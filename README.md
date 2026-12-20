# Collector Bees

The **Collector Bees** series is organized by book and chapter. Titles and file paths are stored in [`book.json`](./book.json), and the compiled manuscript is [`collectorbees.md`](./collectorbees.md).

## Table of contents

### Book One: Bumble

- [Prologue](./book_one/prologue.md)
- [Chapter One](./book_one/chapter_one.md)
- [Chapter Two](./book_one/chapter_two.md)
- [Chapter Three](./book_one/chapter_three.md)
- [Chapter Four](./book_one/chapter_four.md)
- [Chapter Five](./book_one/chapter_five.md)
- [Chapter Six](./book_one/chapter_six.md)
- [Chapter Seven](./book_one/chapter_seven.md)
- [Chapter Eight](./book_one/chapter_eight.md)
- [Chapter Nine](./book_one/chapter_nine.md)
- [Chapter Ten](./book_one/chapter_ten.md)

### Brainstorming

The brainstorming area is treated as a book and organized into its own topic-chapters:

- [Magic system](./brainstorming/magic_system.md)
- [Characters](./brainstorming/characters.md)
- [Naming system](./brainstorming/naming_system.md)
- [Social structure](./brainstorming/social_structure.md)
- [Politics and factions](./brainstorming/politics_and_factions.md)
- [Governance](./brainstorming/governance.md)
- [Hive layout](./brainstorming/hive_layout.md)
- [Tabilist synergies](./brainstorming/tabilist_synergies.md)
- [Future scene](./brainstorming/future_scene.md)
- [Series plan](./brainstorming/series_plan.md)
- [Story notes](./brainstorming/story_notes.md)
- [Credits](./brainstorming/credits.md)

## Compiling

Run this from the repository root to combine every book and chapter back into the manuscript:

```sh
python3 compile.py
```

The script reads the series, book, and chapter headings from [`book.json`](./book.json), reads prose from the source files, and writes [`collectorbees.md`](./collectorbees.md).
