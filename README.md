# Whitespace Stripper

A lightweight Ubuntu desktop app for cleaning up multi-line commands before pasting them into a terminal.

## The Problem

When copying multi-line commands from AI tools (like Claude Code), the lines often carry leading whitespace that breaks the command when pasted directly into a terminal. Python, for example, will throw an `IndentationError` if the code starts with unexpected spaces.

## What It Does

Paste your command into the app — it strips the leading and trailing whitespace from every line while keeping each line on its own line. Then copy it back out and paste into your terminal.

```
    python3 -c "          ──►  python3 -c "
    a = 'hello'           ──►  a = 'hello'
    print(a)              ──►  print(a)
    " 2>/dev/null         ──►  " 2>/dev/null
```

## Features

- **Auto-strip on paste** — whitespace is cleaned the moment you paste (Ctrl+V)
- **Strip Whitespace button** — manually clean whatever is already in the editor
- **Copy All button** — copies the cleaned content back to your clipboard
- **Clear button** — wipes the editor
- **Toggle** — disable auto-strip if you need a raw paste

## Requirements

- Python 3
- Tkinter (`sudo apt install python3-tk` if not already installed)

## Run

```bash
python3 whitespace.py
```

Or double-click the desktop shortcut if you've set one up (see below).

## Desktop Shortcut (Ubuntu)

Create a `.desktop` file at `~/Desktop/whitespace-stripper.desktop`:

```ini
[Desktop Entry]
Version=1.0
Type=Application
Name=Whitespace Stripper
Comment=Paste commands and strip leading/trailing whitespace per line
Exec=python3 /path/to/whitespace.py
Icon=/path/to/eraser.png
Terminal=false
Categories=Utility;TextEditor;
```

Then make it executable:

```bash
chmod +x ~/Desktop/whitespace-stripper.desktop
gio set ~/Desktop/whitespace-stripper.desktop metadata::trusted true
```

## Tip — Bracketed Paste in Terminal

If you see `^[[200~` appearing when you paste in your terminal, enable bracketed paste mode in readline:

```bash
echo 'set enable-bracketed-paste on' >> ~/.inputrc
bind -f ~/.inputrc
```
