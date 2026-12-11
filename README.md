# File Sorter

A Python desktop utility that organizes files into a separate directory by file extension, date, or both. The application uses Tkinter for its graphical interface and the Python standard library for filesystem operations. It copies entries rather than moving or deleting originals.

## Features

- Three sorting methods: extension only, date only, and extension followed by date.
- Selection of 21 predefined file extensions, with case-insensitive matching.
- Unselected and extensionless files grouped under `Miscellaneous`.
- Existing subfolders copied intact rather than recursively reclassified.
- User-selected output location, with a default suggestion of the Desktop when available.
- Fresh output directory for every run to avoid overwriting previous results.
- Validation of source and output locations, with error messages and partial-output reporting.

## Requirements

- Python 3.12 or later (recommended for Windows junction detection).
- Tkinter and a graphical desktop environment.
- No third-party Python packages.

On Debian or Ubuntu, install Tkinter if it is missing:

```bash
sudo apt install python3-tk
```

Check the Tkinter installation with `python -m tkinter`. Substitute `python3` if that is the Python command on your system.

## Getting started

```bash
git clone https://github.com/AmirrezaBah/file-sorter.git
cd file-sorter
python main.py
```

No pip installation is required.

## Usage

1. Click **Select Folder** and choose the source directory.
2. Select a sorting method.
3. For extension-based methods, select one or more formats. Date-only sorting ignores the format selection.
4. Click **Confirm & Sort** and choose an output parent directory outside the source.
5. The application displays the location of the new sorted copy.

The original entries are left in place. If the output directory name is already in use, a numbered suffix is added.

### Example output

For extension-and-date sorting with PDF selected:

```text
Sorted-Documents-Extension_Date/
├── PDF/
│   └── 2025-03-24/
│       └── report.PDF
├── Miscellaneous/
│   └── 2025-03-25/
│       └── notes.txt
└── Folders/
    └── 2025-03-25/
        └── Archive/
            └── original-file.txt
```

Dates are taken from the source entries before copying. The application uses filesystem creation time when available (including Windows creation time), otherwise modification time. Date folders use local calendar dates in YYYY-MM-DD format.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Tkinter interface, input validation, and user feedback |
| `sorter.py` | Copy-based sorting, date selection, and output path safeguards |
| `test_sorter.py` | Standard-library regression tests using temporary folders |
| `requirements.txt` | Documents the absence of third-party packages |

## Testing

Run the filesystem regression tests without opening the GUI:

```bash
python -m unittest -v
```

The tests cover all three sorting modes, uppercase extensions, unselected files, subfolders, repeated runs, invalid destinations, symbolic links, and empty input folders. They operate only on temporary directories.

## Limitations and safeguards

- Only immediate source entries are classified; nested folders are copied as units.
- Symbolic links are not followed. Windows junction detection requires Python 3.12 or later.
- Sorting is synchronous, so the interface may be temporarily unresponsive for large directories.
- A filesystem error can leave a partial output directory; its location is reported. Existing source files are not moved or deleted.
- Sorting creates additional copies and therefore requires sufficient disk space. Choose a trusted output location, particularly when copying sensitive files.

## Author

Amirreza Bahmani
