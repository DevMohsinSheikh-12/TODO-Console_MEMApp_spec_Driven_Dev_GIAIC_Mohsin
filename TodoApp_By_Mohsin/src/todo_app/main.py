"""Main entry point for the Todo Evolution application."""

from .cli import TodoCLI


def main() -> None:
    """Run the Todo Evolution application."""
    cli = TodoCLI(data_file="todo_data.json")
    cli.run()


if __name__ == "__main__":
    main()