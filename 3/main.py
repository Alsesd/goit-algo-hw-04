import colorama, pathlib 
from sys import argv


def directory_tree(path: pathlib.Path, indent: int = 0) -> None:
    """Prints the directory tree structure starting from the given path."""
    if not path.exists():
        print(f"{colorama.Fore.RED}Error: The path '{path}' does not exist.{colorama.Style.RESET_ALL}")
        return

    if not path.is_dir():
        print(f"{colorama.Fore.RED}Error: The path '{path}' is not a directory.{colorama.Style.RESET_ALL}")
        return
    spacing = "  " * indent
    for item in path.iterdir():
        if item.is_dir():
            print(f"{spacing}{colorama.Fore.BLUE}{item.name}/ {colorama.Style.RESET_ALL}")
            directory_tree(item, indent + 1)
        else:
            print(f"{spacing}{colorama.Fore.GREEN}{item.name} {colorama.Style.RESET_ALL}")

if len(argv) < 2:
    print(f"{colorama.Fore.RED}Error: Please provide a directory path as argument.{colorama.Style.RESET_ALL}")
    print(f"Usage: python script.py <directory_path>")
else:
    path = pathlib.Path(argv[1])
    directory_tree(path)