# leetcode_solutions

Python solutions to LeetCode problems, worked through by hand with notes on
the approach and the trade-offs.

Files are named `<difficulty><type>_<problem number>.py` — `E` for easy,
`M` for medium.

`Mproblem_287.py` is the shape the rest are moving toward: the problem
statement, a link to the source, a naive solution kept next to the optimal
one, and comments explaining why the optimal one works.

## Guides

- [Claude Code Field Manual](docs/claude-code-field-manual.html) — an audit of
  these repositories, tested instructions for running `traverse_closure` and
  `survey_tool`, and the terminal, git, and Claude Code fundamentals
  underneath both. Open it in a browser.

## Running a solution

```bash
python3 Mproblem_287.py
```

Most files define a `Solution` class matching LeetCode's harness, so running
them directly does nothing unless the file has its own test block.
