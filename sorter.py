"""Copy files into organized folders without modifying the source."""

import datetime as dt
import os
import shutil
from pathlib import Path


METHOD_NAMES = {1: 'Extension_Only', 2: 'Date_Only', 3: 'Extension_Date'}


def is_link(path):
    # Windows directory junctions also need to be excluded.
    return path.is_symlink() or getattr(os.path, 'isjunction', lambda _: False)(path)


def ignore_links(directory, names):
    return [name for name in names if is_link(Path(directory) / name)]


def file_date(path):
    info = path.stat()
    # Birth time is not available on all filesystems. On Windows, older
    # Python versions expose creation time through st_ctime.
    timestamp = getattr(info, 'st_birthtime', None)
    if timestamp is None:
        timestamp = info.st_ctime if os.name == 'nt' else info.st_mtime
    return dt.datetime.fromtimestamp(timestamp).date().isoformat()


def extension_of(path):
    # os.path.splitext treats the standalone .env filename as extensionless.
    return '.env' if path.name.lower() == '.env' else path.suffix.lower()


def unique_output(parent, name):
    candidate = parent / name
    number = 2
    while True:
        try:
            candidate.mkdir()
            return candidate
        except FileExistsError:
            candidate = parent / f'{name}-{number}'
            number += 1


def sort_folder(source, destination, method, formats=()):
    """Return the new output directory and number of skipped top-level entries."""
    source = Path(source).resolve(strict=True)
    destination = Path(destination).resolve(strict=True)
    if not source.is_dir() or not destination.is_dir():
        raise ValueError('Select existing source and destination directories.')
    if destination == source or source in destination.parents:
        raise ValueError('Choose an output location outside the source folder.')
    if method not in METHOD_NAMES:
        raise ValueError('Select a sorting method.')
    formats = {extension.lower() for extension in formats}
    if method != 2 and not formats:
        raise ValueError('Select at least one file extension.')

    entries = list(source.iterdir())
    output = unique_output(destination, f'Sorted-{source.name or "files"}-{METHOD_NAMES[method]}')
    skipped = 0
    try:
        for entry in entries:
            if is_link(entry) or not (entry.is_file() or entry.is_dir()):
                skipped += 1
                continue
            target = output
            if method in (1, 3):
                if entry.is_dir():
                    target /= 'Folders'
                else:
                    extension = extension_of(entry)
                    target /= extension[1:].upper() if extension in formats else 'Miscellaneous'
            if method in (2, 3):
                target /= file_date(entry)
            target.mkdir(parents=True, exist_ok=True)
            target = target / entry.name
            if target.exists() or target.is_symlink():
                raise FileExistsError(f'Cannot overwrite an existing output entry: {target}')
            if entry.is_dir():
                shutil.copytree(entry, target, ignore=ignore_links)
            else:
                shutil.copy2(entry, target)
    except (OSError, ValueError, OverflowError) as error:
        raise OSError(f'{error}\nPartial output may remain at: {output}') from error
    return output, skipped
