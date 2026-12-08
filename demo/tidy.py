#!/usr/bin/env python3
"""Sort files in a folder into subfolders based on their extensions."""

import argparse
from pathlib import Path
import shutil


EXTENSIONS = {
    "images": ".avif .bmp .gif .heic .heif .ico .jpeg .jpg .png .svg .tif .tiff .webp",
    "documents": ".csv .doc .docx .epub .md .odt .ods .odp .pdf .ppt .pptx .rtf .tsv .txt .xls .xlsx",
    "audio": ".aac .aiff .alac .flac .m4a .mp3 .ogg .opus .wav .wma",
    "video": ".avi .flv .m4v .mkv .mov .mp4 .mpeg .mpg .webm .wmv",
    "archives": ".7z .bz2 .gz .rar .tar .tbz2 .tgz .txz .xz .zip .zst",
}
TYPE_BY_EXTENSION = {
    extension: category
    for category, extensions in EXTENSIONS.items()
    for extension in extensions.split()
}


def tidy(folder: Path, dry_run: bool) -> dict[str, int]:
    planned = set()
    destination_counts: dict[str, int] = {}
    for source in sorted(folder.iterdir()):
        if source.is_symlink() or not source.is_file():
            continue

        category = TYPE_BY_EXTENSION.get(source.suffix.lower(), "other")
        target_folder = folder / category
        if target_folder.is_symlink() or (target_folder.exists() and not target_folder.is_dir()):
            raise OSError(f"Cannot use {target_folder} as a destination folder")

        target = target_folder / source.name
        number = 1
        while target in planned or target.exists() or target.is_symlink():
            target = target_folder / f"{source.stem} ({number}){source.suffix}"
            number += 1
        planned.add(target)

        if category not in destination_counts:
            destination_counts[category] = 0
        destination_counts[category] += 1

        if dry_run:
            print(f"Would move {source} -> {target}")
        else:
            target_folder.mkdir(exist_ok=True)
            shutil.move(str(source), str(target))

    return destination_counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="folder containing the files to sort")
    parser.add_argument("--dry-run", action="store_true", help="print planned moves only")
    parser.add_argument("--summary", action="store_true", help="print summary of file counts by destination folder")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error(f"not a directory: {args.folder}")

    try:
        destination_counts = tidy(args.folder, args.dry_run)
    except OSError as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    
    if args.summary:
        print()
        for category, count in sorted(destination_counts.items()):
            print(f"Folder {category}: {count} file(s)")


if __name__ == "__main__":
    main()
