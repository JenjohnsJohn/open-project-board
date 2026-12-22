# open-project-board

**Developer preview · MIT**

## Purpose

Move project cards through a board with a work limit.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

```text\nadd a "Write docs"\nstart a\nfinish a\ncolumn done\nshow\nbackup\nquit\n```

The application saves state atomically in `open-project-board.json`. `backup` replaces the previous snapshot, and `restore` replaces the current state from that trusted local snapshot.

## Commands

`add ID "TITLE"`, `start ID`, `finish ID`, and `column STATUS`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

Two active cards maximum per local board. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

