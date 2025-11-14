import sys
from pathlib import Path
from colorama import init, Fore

init(autoreset=True)

DIR_COLOR = Fore.CYAN
FILE_COLOR = Fore.GREEN
ERROR_COLOR = Fore.RED


def print_tree(root: Path, prefix: str = ""):
    try:
        entries = list(root.iterdir())
    except Exception as error:
        print(prefix + ERROR_COLOR + f"[Error: {error}]")
        return

    folders = []
    files = []

    for e in entries:
        if e.is_dir():
            folders.append(e)
        else:
            files.append(e)

    folders.sort()
    files.sort()

    all_entries = folders + files

    for index, entry in enumerate(all_entries):
        is_last = (index == len(all_entries) - 1)
        branch = "┗━ " if is_last else "┣━ "

        if entry.is_dir():
            print(prefix + branch + DIR_COLOR + f"{entry.name}/")
            if is_last:
                print_tree(entry, prefix + "   ")
            else:
                print_tree(entry, prefix + "┃  ")
        else:
            print(prefix + branch + FILE_COLOR + entry.name)


def main() -> int:
    if len(sys.argv) != 2:
        print(ERROR_COLOR + "You should set path as argument: python hw03.py /path/to/folder")
        return -2

    path_str = sys.argv[1]
    path = Path(path_str)

    if not path.exists():
        print(ERROR_COLOR + f"Error: invalid path [{path}]")
        return -1

    if not path.is_dir():
        print(ERROR_COLOR + f"Error: path is not folder [{path}]")
        return -1

    print(DIR_COLOR + f"{path.name}/")
    print_tree(path)
    return 0


main()