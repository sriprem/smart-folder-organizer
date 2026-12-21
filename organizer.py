
import argparse
import shutil
from pathlib import Path

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"]
}


def get_category(file):
    extension = file.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_path = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not new_path.exists():
            return new_path
        counter += 1


def organize_folder(folder, dry_run=False):
    folder = Path(folder).expanduser().resolve()

    if not folder.is_dir():
        raise ValueError("Please provide a valid folder.")

    moved = 0

    for file in list(folder.iterdir()):
        if not file.is_file():
            continue

        category = get_category(file)
        destination_folder = folder / category
        destination = unique_path(destination_folder / file.name)

        if dry_run:
            print(f"[PREVIEW] {file.name} -> {category}/")
        else:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))
            print(f"[MOVED] {file.name} -> {category}/")

        moved += 1

    print(f"\nFinished! {moved} files processed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Automatically organize files by type."
    )

    parser.add_argument("folder", help="Folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    args = parser.parse_args()

    try:
        organize_folder(args.folder, args.dry_run)
    except ValueError as error:
        parser.error(str(error))
