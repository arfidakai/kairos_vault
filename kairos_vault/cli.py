import argparse
from .storage import add_note, list_notes, search_notes, show_note


def main():
    parser = argparse.ArgumentParser(prog="kairos-vault", description="Kairos-Vault PKM CLI")
    sub = parser.add_subparsers(dest="command")

    add = sub.add_parser("add", help="Add a new note")
    add.add_argument("title")

    sub.add_parser("list", help="List notes")

    show = sub.add_parser("show", help="Show a note by filename")
    show.add_argument("filename")

    search = sub.add_parser("search", help="Search notes")
    search.add_argument("query")

    args = parser.parse_args()

    if args.command == "add":
        add_note(args.title)
    elif args.command == "list":
        list_notes()
    elif args.command == "show":
        show_note(args.filename)
    elif args.command == "search":
        search_notes(args.query)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
