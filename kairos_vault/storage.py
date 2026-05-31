import os
import datetime
import re

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
NOTES_DIR = os.path.join(BASE_DIR, "notes")


def _ensure_notes_dir():
    os.makedirs(NOTES_DIR, exist_ok=True)


def _slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return s


def add_note(title: str):
    _ensure_notes_dir()
    slug = _slugify(title)
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{timestamp}-{slug}.md"
    path = os.path.join(NOTES_DIR, filename)
    header = f"# {title}\n\nCreated: {datetime.datetime.now().isoformat()}\n\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(header)
    print(f"Created note: {filename}")


def list_notes():
    _ensure_notes_dir()
    files = sorted(os.listdir(NOTES_DIR))
    if not files:
        print("No notes found.")
        return
    for fn in files:
        print(fn)


def show_note(filename: str):
    path = os.path.join(NOTES_DIR, filename)
    if not os.path.exists(path):
        print("Note not found:", filename)
        return
    with open(path, encoding="utf-8") as f:
        print(f.read())


def search_notes(query: str):
    _ensure_notes_dir()
    matches = []
    for fn in os.listdir(NOTES_DIR):
        path = os.path.join(NOTES_DIR, fn)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if query.lower() in text.lower() or query.lower() in fn.lower():
            matches.append(fn)
    if not matches:
        print("No matches found for:", query)
        return
    for m in matches:
        print(m)
