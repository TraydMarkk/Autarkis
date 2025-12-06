# Autarkis

**Vampire: The Masquerade 20th Anniversary Edition Character Creator**

Autarkis is a GTK4/Adwaita-based character creation tool for *Vampire: The Masquerade 20th Anniversary Edition* (V20). Create, manage, and track your Kindred characters with a modern, intuitive interface.

## Features

- Complete V20 character creation with all 13 Clans plus Caitiff
- All Disciplines, Attributes, Abilities, and Backgrounds
- 15 Paths of Enlightenment with automatic virtue switching
- Comprehensive Merits and Flaws system
- Three-mode character creation (Creation → Freebie Points → Experience)
- Dynamic generation system with Generation Background support
- Multiple derangements support
- Character save/load and export functionality
- Homebrew rules settings

## Requirements

### System Dependencies

**Arch Linux:**
```bash
sudo pacman -S gtk4 libadwaita python-gobject
```

**Debian/Ubuntu:**
```bash
sudo apt install gir1.2-gtk-4.0 gir1.2-adw-1 python3-gi
```

**Fedora:**
```bash
sudo dnf install gtk4 libadwaita python3-gobject
```

### Python Dependencies

- Python 3.10 or higher
- PyGObject >= 3.42.0

## Installation

```bash
git clone https://github.com/autarkis/autarkis.git
cd autarkis
pip install -e .
```

## Usage

Run Autarkis:
```bash
autarkis
```

Or directly:
```bash
python -m autarkis.gui
```

Characters are saved to `~/.local/share/autarkis/characters/` as Markdown files with embedded JSON data.

## Project Structure

```
autarkis/
├── autarkis/
│   ├── __init__.py
│   ├── character.py
│   ├── data.py
│   └── gui.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── LICENSE
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

Autarkis is a fan-made tool and is not affiliated with or endorsed by White Wolf Publishing, Paradox Interactive, or any related entities. *Vampire: The Masquerade* and related trademarks are the property of their respective owners.
