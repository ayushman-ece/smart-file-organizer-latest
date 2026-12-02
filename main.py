
import argparse
import shutil
from pathlib import Path
from collections import defaultdict


CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".java", ".cpp", ".js", ".html", ".css"]
}


def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def unique_destination(path):
    if not path.exists():
        return path

    counter = 1

    while True:
        new_path = path.with_name(
            f"{path.stem}_{counter}{path.suffix}"
        )

        if not new_path.exists():
            return new_path

        counter += 1


def organize_folder(folder, dry_run=False):
    folder = Path(folder).resolve()

    if not folder.exists() or not folder.is_dir():
        raise ValueError("Please provide a valid folder.")

    summary = defaultdict(int)

    for file_path in list(folder.iterdir()):
        if not file_path.is_file():
            continue

        category = get_category(file_path.suffix.lower())
        destination_folder = folder / category
        destination = unique_destination(
            destination_folder / file_path.name
        )

        if dry_run:
            print(f"[PREVIEW] {file_path.name} -> {category}/")
        else:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(file_path), str(destination))
            print(f"[MOVED] {file_path.name} -> {category}/")

        summary[category] += 1

    print("\n===== ORGANIZATION SUMMARY =====")

    if not summary:
        print("No files found to organize.")

    for category, count in sorted(summary.items()):
        print(f"{category}: {count} files")

    print(f"Total files: {sum(summary.values())}")

    if dry_run:
        print("\nPreview only. No files were moved.")


def main():
    parser = argparse.ArgumentParser(
        description="Automatically organize files by extension."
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
    except (ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
