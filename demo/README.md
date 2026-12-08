# tidy.py

`tidy.py` sorts the files directly inside a folder by extension. It creates
`images`, `documents`, `audio`, `video`, `archives`, and `other` as needed.
Files in subfolders stay where they are, and duplicate names get a numbered
suffix such as `photo (1).jpg`.

## Usage

Run from the repository root with Python 3. No package installation is required.

```sh
# Preview where the sample files would go.
python3 tidy.py --dry-run ./messy

# Try an actual move in a disposable folder.
demo_dir=$(mktemp -d)
touch "$demo_dir/photo.JPG" "$demo_dir/notes.txt"
python3 tidy.py "$demo_dir"

# Show command-line help.
python3 tidy.py --help
```
