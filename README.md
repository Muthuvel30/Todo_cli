# To-Do CLI

A command-line to-do manager built in Python. Supports adding, viewing,
marking complete, and deleting tasks, with tasks saved to disk (JSON)
so they persist between runs.

## Two versions

This repo contains the same app built two ways:

- **`functional/`** — the original version, built with functions and a
  list of dictionaries.
- **`oop/`** — a refactor into classes (`Task` and `TodoList`), built to
  practice object-oriented design as a foundation for larger projects.

The OOP version was a deliberate refactor of the functional one — same
features, restructured to bundle data and behavior into objects.

## Features

- Add, view, mark done, and delete tasks (full CRUD)
- Persistent storage via JSON — tasks survive after closing
- Input validation and error handling (bad input, missing/corrupt file)

## Run it

```bash
python oop/todo.py
```

(or `python functional/todo.py` for the functional version)

## What I practiced

Functions, lists, dictionaries, file I/O, JSON serialization,
exception handling, and — in the OOP version — classes, methods,
composition, and converting objects to/from stored data.
