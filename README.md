# Autarkis

**Vampire: The Masquerade 20th Anniversary Edition Character Creator**

Autarkis is a GTK4/Adwaita-based character creation tool for *Vampire: The Masquerade 20th Anniversary Edition* (V20). Create, manage, and track your Kindred characters with a modern, intuitive interface.

## Features

- **Complete V20 Character Creation**
  - All 13 Clans (Assamite, Brujah, Followers of Set, Gangrel, Giovanni, Lasombra, Malkavian, Nosferatu, Ravnos, Toreador, Tremere, Tzimisce, Ventrue) plus Caitiff
  - All Disciplines, Attributes, Abilities, and Backgrounds
  - 15 Paths of Enlightenment with automatic virtue switching
  - Comprehensive Merits and Flaws system

- **Three-Mode Character Creation**
  - **Creation Mode**: Distribute dots according to V20 creation rules (7/5/3 attributes, 13/9/5 abilities, etc.)
  - **Freebie Point Mode**: Spend freebie points with automatic cost calculations
  - **Experience Mode**: Track XP spending with generation-based cost modifiers

- **Dynamic Generation System**
  - Generation Background automatically lowers effective generation
  - All trait maximums (attributes, abilities, disciplines, backgrounds) respect generation limits
  - Blood pool and blood per turn calculated from effective generation

- **Path of Enlightenment Support**
  - All 15 Paths from V20
  - Automatic virtue switching (Conscience/Self-Control vs. Conviction/Instinct)
  - Proper starting dot calculations for each path

- **Multiple Derangements**
  - Add multiple derangements dynamically
  - Automatic derangement tracking for Malkavians and others

- **Character Management**
  - Save characters as Markdown files with embedded JSON data
  - Export to plain text format
  - Character list sidebar for easy navigation
  - Progress tracker showing creation status

## Requirements

### System Dependencies

Autarkis requires GTK4 and libadwaita system libraries:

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

1. Clone the repository:
```bash
git clone https://github.com/autarkis/autarkis.git
cd autarkis
```

2. Install the package:
```bash
pip install -e .
```

Or install dependencies directly:
```bash
pip install -r requirements.txt
```

## Usage

### Running Autarkis

After installation, run:
```bash
autarkis
```

Or run directly:
```bash
python -m autarkis.gui
```

### Character Creation Workflow

1. **Create a New Character**: Click "New Character" in the character list sidebar
2. **Set Identity**: Enter name, player, chronicle, concept, clan, generation, etc.
3. **Distribute Creation Dots**:
   - Set attribute priorities (Physical/Social/Mental: primary/secondary/tertiary)
   - Set ability priorities (Talents/Skills/Knowledges: primary/secondary/tertiary)
   - Distribute dots according to V20 rules (7/5/3 for attributes, 13/9/5 for abilities)
   - Assign 3 discipline dots
   - Assign 5 background dots
   - Distribute 7 virtue dots (Conscience/Self-Control start at 1, Courage starts at 0)
4. **Select Path**: Choose Humanity or a Path of Enlightenment (virtues update automatically)
5. **Add Merits & Flaws**: Select from comprehensive lists
6. **Advance to Freebie Mode**: Click "Advance to Freebie Mode" in the progress tracker
7. **Spend Freebie Points**: Use remaining points to improve traits
8. **Advance to XP Mode**: Track experience spending as the character progresses

### Character Files

Characters are saved to `~/.local/share/autarkis/characters/` as Markdown files. Each file contains:
- Human-readable character sheet in Markdown format
- Embedded JSON data for programmatic loading

You can also export characters to plain text format using the "Export TXT" button.

## Character Creation Rules

### Attributes (7/5/3 Priority)
- Primary category: 7 dots
- Secondary category: 5 dots
- Tertiary category: 3 dots
- All attributes start at 1 (except Nosferatu Appearance at 0)

### Abilities (13/9/5 Priority)
- Primary category: 13 dots
- Secondary category: 9 dots
- Tertiary category: 5 dots
- Maximum 3 dots per ability at creation

### Disciplines
- 3 dots total at creation
- Must be from Clan Disciplines (or any for Caitiff)

### Backgrounds
- 5 dots total at creation
- Generation background lowers effective generation by 1 per dot

### Virtues
- 7 dots to distribute
- Conscience/Self-Control start at 1 (base dot)
- Conviction/Instinct start at 0 (no base dot)
- Courage starts at 0

### Freebie Points
- Base: 15 points
- Flaws can add up to 7 additional points
- Merits cost freebie points

### Generation Limits
- Generations 15-8: Max trait rating 5
- Generation 7: Max trait rating 6
- Generation 6: Max trait rating 7
- Generation 5: Max trait rating 8
- Generation 4: Max trait rating 9

## Project Structure

```
autarkis/
├── autarkis/
│   ├── __init__.py      # Package initialization
│   ├── character.py     # Character data model
│   ├── data.py          # V20 game data (clans, disciplines, etc.)
│   └── gui.py           # GTK4/Adwaita interface
├── pyproject.toml       # Project configuration
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── LICENSE             # MIT License
```

## Development

Autarkis is based on the original MageMaker project, adapted for Vampire: The Masquerade 20th Anniversary Edition.

### Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Based on the MageMaker project structure
- Game rules and content from *Vampire: The Masquerade 20th Anniversary Edition* by White Wolf Publishing
- Built with GTK4 and libadwaita

## Disclaimer

Autarkis is a fan-made tool and is not affiliated with or endorsed by White Wolf Publishing, Paradox Interactive, or any related entities. *Vampire: The Masquerade* and related trademarks are the property of their respective owners.

