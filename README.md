# books.pontovinte.com

Short, permanent links for the web sources cited in *Software Oriented to Change*.
`https://books.pontovinte.com/n41` sends the reader to the source of note 41.

- `links.tsv` is the single source of truth (path, target, note number).
- `make` regenerates `docs/`, which GitHub Pages serves (branch `main`, folder `/docs`).
- If a source moves, change its target in `links.tsv`, run `make`, commit. The printed link stays the same.

Never reuse or delete a path once the book is printed.
