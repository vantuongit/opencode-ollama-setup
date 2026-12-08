# Repository Guidelines

## Project Structure

- `tidy.py` is the Python command-line entry point. The `EXTENSIONS` mapping defines file categories, and `tidy()` handles file discovery and moves.
- `messy/` contains sample files covering images, documents, audio, video, archives, and other files. Keep the sample files in place so contributors can repeat the same dry run.

## Development Commands

Use Python 3 from the repository root. The script uses the standard library and runs directly.

- `python3 tidy.py --help` shows the CLI arguments and options.
- `python3 tidy.py --dry-run ./messy` previews how the sample files will be sorted.
- `python3 tidy.py /path/to/scratch-folder` sorts files in a disposable folder and creates category directories as needed.

## Coding Style

Use four spaces for indentation, `snake_case` for functions and variables, and `UPPER_CASE` for module constants. Use `pathlib.Path` for filesystem paths. Add recognized extensions in lowercase to the appropriate entry in `EXTENSIONS`. The lookup already handles mixed-case filenames.

## Testing Guidelines

The repository currently uses manual checks. Run the sample dry run and verify that it prints source and destination paths without creating category directories. To verify changes to file moves, use a temporary folder. Include an uppercase extension, an unknown extension, a nested file, and an existing destination with the same name. Check that nested files stay in place and both copies survive a filename collision.

## Commits and Pull Requests

The Git history has one short, lowercase subject, `messy downloads folder`. Use a concise subject that identifies the change. In pull requests, describe any changes to sorting or CLI behavior, list the commands you ran, and link a related issue when one exists.
