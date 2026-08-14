# File Organizer

A command-line tool that tidies up a messy folder by sorting files into subfolders — either by **file type** (Images, Documents, Other) or by **last modified date** (e.g. `2026-08`).

## How it works

- Scans the target folder for files (ignoring subfolders)
- Based on user choice, sorts either by extension or by modified date
- Creates destination subfolders automatically and moves each file into place

## Usage

```bash
python organizer.py
```
You'll be prompted to choose sorting mode (type or date) and enter the folder path to organize.

## Tech

Python, `os`, `shutil`, `datetime`
