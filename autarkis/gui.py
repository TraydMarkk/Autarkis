"""
Autarkis GTK4/Adwaita GUI
V20 Vampire Character Creator
Main application window with three-panel layout
"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw, Gio, GLib, Pango

import os
from pathlib import Path
from .character import Character
from .data import (
    ATTRIBUTES, ABILITIES, DISCIPLINES, CLANS, BACKGROUNDS,
    ARCHETYPES, MERITS, FLAWS, DERANGEMENTS, SECTS, CONCEPTS,
    CREATION_RULES, FREEBIE_COSTS, EXPERIENCE_COSTS, GENERATION_TRAITS,
    PATHS
)


class DotRating(Gtk.Box):
    """Widget for displaying/editing dot ratings (1-5 or 1-10)."""
    
    def __init__(self, max_dots: int = 5, current: int = 0, min_dots: int = 0,
                 on_change=None, editable: bool = True, display_max: int = 10):
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        
        self.max_dots = max_dots
        self.display_max = display_max  # Maximum dots to display (for generation scaling)
        self.min_dots = min_dots
        self.current = current
        self.on_change = on_change
        self.editable = editable
        self.buttons = []
        
        for i in range(display_max):
            btn = Gtk.Button()
            btn.set_has_frame(False)
            btn.add_css_class("dot-button")
            btn.set_size_request(20, 20)
            btn.connect("clicked", self._on_dot_clicked, i + 1)
            if not editable:
                btn.set_sensitive(False)
            self.buttons.append(btn)
            self.append(btn)
        
        self._update_display()
    
    def _on_dot_clicked(self, button, dot_num):
        if not self.editable:
            return
        
        # Cannot click beyond max_dots
        if dot_num > self.max_dots:
            return
        
        # Clicking the current dot reduces by 1, otherwise set to that dot
        if dot_num == self.current:
            new_val = max(self.min_dots, dot_num - 1)
        else:
            new_val = max(self.min_dots, dot_num)
        
        self.set_value(new_val)
    
    def _update_display(self):
        for i, btn in enumerate(self.buttons):
            # Show/hide buttons beyond display range
            if i >= self.display_max:
                btn.set_visible(False)
                continue
            else:
                btn.set_visible(True)
            
            # Dim buttons beyond current max
            if i >= self.max_dots:
                btn.set_label("○")
                btn.add_css_class("dot-disabled")
                btn.remove_css_class("dot-filled")
                btn.remove_css_class("dot-empty")
                btn.set_sensitive(False)
            elif i < self.current:
                btn.set_label("●")
                btn.add_css_class("dot-filled")
                btn.remove_css_class("dot-empty")
                btn.remove_css_class("dot-disabled")
                btn.set_sensitive(self.editable)
            else:
                btn.set_label("○")
                btn.add_css_class("dot-empty")
                btn.remove_css_class("dot-filled")
                btn.remove_css_class("dot-disabled")
                btn.set_sensitive(self.editable)
    
    def set_value(self, value: int):
        old_value = self.current
        self.current = max(self.min_dots, min(value, self.max_dots))
        self._update_display()
        if self.on_change and old_value != self.current:
            self.on_change(self.current)
    
    def get_value(self) -> int:
        return self.current
    
    def set_max_dots(self, max_dots: int):
        """Update the maximum dots allowed (for generation changes)."""
        self.max_dots = max_dots
        if self.current > max_dots:
            self.current = max_dots
        self._update_display()
    
    def set_min_dots(self, min_dots: int):
        """Update the minimum dots required."""
        self.min_dots = min_dots
        if self.current < min_dots:
            self.current = min_dots
        self._update_display()
    
    def set_editable(self, editable: bool):
        self.editable = editable
        self._update_display()


class TraitRow(Gtk.Box):
    """Row widget for a single trait with label and dot rating."""
    
    def __init__(self, name: str, max_dots: int = 5, current: int = 0,
                 min_dots: int = 0, on_change=None, editable: bool = True,
                 show_specialty: bool = False, display_max: int = 10):
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.set_hexpand(True)
        
        self.name = name
        self.on_change = on_change
        
        # Label
        label = Gtk.Label(label=name)
        label.set_xalign(0)
        label.set_hexpand(True)
        label.set_width_chars(15)
        self.append(label)
        
        # Specialty entry (optional)
        self.specialty_entry = None
        if show_specialty:
            self.specialty_entry = Gtk.Entry()
            self.specialty_entry.set_placeholder_text("Specialty")
            self.specialty_entry.set_width_chars(12)
            self.append(self.specialty_entry)
        
        # Dot rating
        self.dots = DotRating(max_dots, current, min_dots,
                             self._on_dots_changed, editable, display_max)
        self.append(self.dots)
    
    def _on_dots_changed(self, value):
        if self.on_change:
            self.on_change(self.name, value)
    
    def set_value(self, value: int):
        self.dots.set_value(value)
    
    def get_value(self) -> int:
        return self.dots.get_value()
    
    def set_max_dots(self, max_dots: int):
        """Update the maximum dots allowed."""
        self.dots.set_max_dots(max_dots)


class CharacterEditor(Gtk.Box):
    """Main character editing panel."""
    
    def __init__(self, app):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        self.app = app
        self.character = None
        self.trait_widgets = {}
        self._updating = False
        
        # Create scrolled content
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        
        # Main content box
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        content.set_margin_start(16)
        content.set_margin_end(16)
        content.set_margin_top(16)
        content.set_margin_bottom(16)
        
        # Build sections
        content.append(self._create_identity_section())
        content.append(Gtk.Separator())
        content.append(self._create_attributes_section())
        content.append(Gtk.Separator())
        content.append(self._create_abilities_section())
        content.append(Gtk.Separator())
        content.append(self._create_disciplines_section())
        content.append(Gtk.Separator())
        content.append(self._create_backgrounds_section())
        content.append(Gtk.Separator())
        content.append(self._create_virtues_section())
        content.append(Gtk.Separator())
        content.append(self._create_core_traits_section())
        content.append(Gtk.Separator())
        content.append(self._create_merits_flaws_section())
        content.append(Gtk.Separator())
        content.append(self._create_notes_section())
        
        scrolled.set_child(content)
        self.append(scrolled)
    
    def _create_section_header(self, title: str) -> Gtk.Label:
        label = Gtk.Label(label=title)
        label.add_css_class("title-2")
        label.set_xalign(0)
        label.set_margin_top(8)
        label.set_margin_bottom(4)
        return label
    
    def _create_identity_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Identity"))
        
        # Name row
        name_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        name_label = Gtk.Label(label="Name:")
        name_label.set_width_chars(12)
        name_label.set_xalign(0)
        self.name_entry = Gtk.Entry()
        self.name_entry.set_hexpand(True)
        self.name_entry.connect("changed", self._on_identity_changed, "name")
        name_box.append(name_label)
        name_box.append(self.name_entry)
        section.append(name_box)
        
        # Player and Chronicle
        row1 = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        
        player_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        player_label = Gtk.Label(label="Player:")
        player_label.set_width_chars(12)
        player_label.set_xalign(0)
        self.player_entry = Gtk.Entry()
        self.player_entry.set_hexpand(True)
        self.player_entry.connect("changed", self._on_identity_changed, "player")
        player_box.append(player_label)
        player_box.append(self.player_entry)
        player_box.set_hexpand(True)
        row1.append(player_box)
        
        chron_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        chron_label = Gtk.Label(label="Chronicle:")
        chron_label.set_width_chars(12)
        chron_label.set_xalign(0)
        self.chronicle_entry = Gtk.Entry()
        self.chronicle_entry.set_hexpand(True)
        self.chronicle_entry.connect("changed", self._on_identity_changed, "chronicle")
        chron_box.append(chron_label)
        chron_box.append(self.chronicle_entry)
        chron_box.set_hexpand(True)
        row1.append(chron_box)
        
        section.append(row1)
        
        # Concept
        concept_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        concept_label = Gtk.Label(label="Concept:")
        concept_label.set_width_chars(12)
        concept_label.set_xalign(0)
        self.concept_combo = Gtk.ComboBoxText()
        self.concept_combo.set_entry_text_column(0)
        self.concept_combo.append_text("")
        for concept in CONCEPTS:
            self.concept_combo.append_text(concept)
        self.concept_combo.set_hexpand(True)
        self.concept_combo.connect("changed", self._on_identity_changed, "concept")
        concept_box.append(concept_label)
        concept_box.append(self.concept_combo)
        section.append(concept_box)
        
        # Clan and Generation
        clan_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        
        clan_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        clan_label = Gtk.Label(label="Clan:")
        clan_label.set_width_chars(12)
        clan_label.set_xalign(0)
        self.clan_combo = Gtk.ComboBoxText()
        self.clan_combo.append_text("")
        for clan in sorted(CLANS.keys()):
            self.clan_combo.append_text(clan)
        self.clan_combo.set_hexpand(True)
        self.clan_combo.connect("changed", self._on_clan_changed)
        clan_box.append(clan_label)
        clan_box.append(self.clan_combo)
        clan_box.set_hexpand(True)
        clan_row.append(clan_box)
        
        gen_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        gen_label = Gtk.Label(label="Generation:")
        gen_label.set_width_chars(12)
        gen_label.set_xalign(0)
        self.generation_spin = Gtk.SpinButton.new_with_range(4, 15, 1)
        self.generation_spin.set_value(13)
        self.generation_spin.connect("value-changed", self._on_generation_changed)
        gen_box.append(gen_label)
        gen_box.append(self.generation_spin)
        gen_box.set_hexpand(True)
        clan_row.append(gen_box)
        
        section.append(clan_row)
        
        # Sire and Sect
        sire_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        
        sire_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        sire_label = Gtk.Label(label="Sire:")
        sire_label.set_width_chars(12)
        sire_label.set_xalign(0)
        self.sire_entry = Gtk.Entry()
        self.sire_entry.set_hexpand(True)
        self.sire_entry.connect("changed", self._on_identity_changed, "sire")
        sire_box.append(sire_label)
        sire_box.append(self.sire_entry)
        sire_box.set_hexpand(True)
        sire_row.append(sire_box)
        
        sect_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        sect_label = Gtk.Label(label="Sect:")
        sect_label.set_width_chars(12)
        sect_label.set_xalign(0)
        self.sect_combo = Gtk.ComboBoxText()
        self.sect_combo.append_text("")
        for sect in SECTS.keys():
            self.sect_combo.append_text(sect)
        self.sect_combo.set_hexpand(True)
        self.sect_combo.connect("changed", self._on_identity_changed, "sect")
        sect_box.append(sect_label)
        sect_box.append(self.sect_combo)
        sect_box.set_hexpand(True)
        sire_row.append(sect_box)
        
        section.append(sire_row)
        
        # Nature and Demeanor
        arch_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        
        nature_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        nature_label = Gtk.Label(label="Nature:")
        nature_label.set_width_chars(12)
        nature_label.set_xalign(0)
        self.nature_combo = Gtk.ComboBoxText()
        self.nature_combo.append_text("")
        for archetype in sorted(ARCHETYPES.keys()):
            self.nature_combo.append_text(archetype)
        self.nature_combo.set_hexpand(True)
        self.nature_combo.connect("changed", self._on_identity_changed, "nature")
        nature_box.append(nature_label)
        nature_box.append(self.nature_combo)
        nature_box.set_hexpand(True)
        arch_row.append(nature_box)
        
        demeanor_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        demeanor_label = Gtk.Label(label="Demeanor:")
        demeanor_label.set_width_chars(12)
        demeanor_label.set_xalign(0)
        self.demeanor_combo = Gtk.ComboBoxText()
        self.demeanor_combo.append_text("")
        for archetype in sorted(ARCHETYPES.keys()):
            self.demeanor_combo.append_text(archetype)
        self.demeanor_combo.set_hexpand(True)
        self.demeanor_combo.connect("changed", self._on_identity_changed, "demeanor")
        demeanor_box.append(demeanor_label)
        demeanor_box.append(self.demeanor_combo)
        demeanor_box.set_hexpand(True)
        arch_row.append(demeanor_box)
        
        section.append(arch_row)
        
        # Clan weakness display
        weakness_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        weakness_header = Gtk.Label(label="Clan Weakness:")
        weakness_header.set_xalign(0)
        weakness_header.add_css_class("heading")
        self.weakness_label = Gtk.Label(label="")
        self.weakness_label.set_xalign(0)
        self.weakness_label.set_wrap(True)
        self.weakness_label.add_css_class("dim-label")
        weakness_box.append(weakness_header)
        weakness_box.append(self.weakness_label)
        section.append(weakness_box)
        
        return section
    
    def _create_attributes_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Attributes"))
        
        # Priority selection
        priority_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        priority_label = Gtk.Label(label="Priorities:")
        priority_label.set_margin_end(8)
        priority_box.append(priority_label)
        
        self.attr_priority_combos = {}
        priorities = ["", "primary", "secondary", "tertiary"]
        
        for category in ["Physical", "Social", "Mental"]:
            cat_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
            cat_label = Gtk.Label(label=f"{category}:")
            combo = Gtk.ComboBoxText()
            for p in priorities:
                combo.append_text(p.capitalize() if p else "—")
            combo.set_active(0)
            combo.connect("changed", self._on_attr_priority_changed, category)
            self.attr_priority_combos[category] = combo
            cat_box.append(cat_label)
            cat_box.append(combo)
            priority_box.append(cat_box)
        
        section.append(priority_box)
        
        # Attribute rows in columns
        attr_grid = Gtk.Grid()
        attr_grid.set_column_spacing(32)
        attr_grid.set_row_spacing(4)
        
        col = 0
        for category, attrs in ATTRIBUTES.items():
            header = Gtk.Label(label=category.upper())
            header.add_css_class("heading")
            header.set_margin_bottom(4)
            attr_grid.attach(header, col, 0, 1, 1)
            
            for row, attr in enumerate(attrs, 1):
                min_val = 0 if attr == "Appearance" else 1
                # display_max=9 to accommodate up to 4th gen vampires
                trait_row = TraitRow(attr, 5, 1, min_val, self._on_attribute_changed, display_max=9)
                self.trait_widgets[f"attr_{attr}"] = trait_row
                attr_grid.attach(trait_row, col, row, 1, 1)
            
            col += 1
        
        section.append(attr_grid)
        return section
    
    def _create_abilities_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Abilities"))
        
        # Priority selection
        priority_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        priority_label = Gtk.Label(label="Priorities:")
        priority_label.set_margin_end(8)
        priority_box.append(priority_label)
        
        self.ability_priority_combos = {}
        priorities = ["", "primary", "secondary", "tertiary"]
        
        for category in ["Talents", "Skills", "Knowledges"]:
            cat_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
            cat_label = Gtk.Label(label=f"{category}:")
            combo = Gtk.ComboBoxText()
            for p in priorities:
                combo.append_text(p.capitalize() if p else "—")
            combo.set_active(0)
            combo.connect("changed", self._on_ability_priority_changed, category)
            self.ability_priority_combos[category] = combo
            cat_box.append(cat_label)
            cat_box.append(combo)
            priority_box.append(cat_box)
        
        section.append(priority_box)
        
        # Abilities grid
        grid = Gtk.Grid()
        grid.set_column_spacing(32)
        grid.set_row_spacing(4)
        
        col = 0
        for category, abilities in ABILITIES.items():
            header = Gtk.Label(label=category.upper())
            header.add_css_class("heading")
            header.set_margin_bottom(4)
            grid.attach(header, col, 0, 1, 1)
            
            for row, ability in enumerate(abilities, 1):
                # display_max=9 to accommodate up to 4th gen vampires
                trait_row = TraitRow(ability, 5, 0, 0, self._on_ability_changed,
                                    show_specialty=True, display_max=9)
                self.trait_widgets[f"ability_{ability}"] = trait_row
                grid.attach(trait_row, col, row, 1, 1)
            
            col += 1
        
        section.append(grid)
        return section
    
    def _create_disciplines_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Disciplines"))
        
        # Clan disciplines indicator
        self.clan_disc_label = Gtk.Label(label="Clan Disciplines: None selected")
        self.clan_disc_label.set_xalign(0)
        self.clan_disc_label.add_css_class("dim-label")
        section.append(self.clan_disc_label)
        
        # Discipline grid
        disc_flow = Gtk.FlowBox()
        disc_flow.set_selection_mode(Gtk.SelectionMode.NONE)
        disc_flow.set_max_children_per_line(4)
        disc_flow.set_column_spacing(16)
        disc_flow.set_row_spacing(4)
        
        for disc in sorted(DISCIPLINES):
            # display_max=9 to accommodate up to 4th gen vampires
            trait_row = TraitRow(disc, 5, 0, 0, self._on_discipline_changed, display_max=9)
            self.trait_widgets[f"disc_{disc}"] = trait_row
            disc_flow.append(trait_row)
        
        section.append(disc_flow)
        return section
    
    def _create_backgrounds_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Backgrounds"))
        
        bg_flow = Gtk.FlowBox()
        bg_flow.set_selection_mode(Gtk.SelectionMode.NONE)
        bg_flow.set_max_children_per_line(3)
        bg_flow.set_column_spacing(16)
        bg_flow.set_row_spacing(4)
        
        for bg_name, bg_desc in BACKGROUNDS:
            # display_max=9 to accommodate up to 4th gen vampires
            trait_row = TraitRow(bg_name, 5, 0, 0, self._on_background_changed, display_max=9)
            trait_row.set_tooltip_text(bg_desc)
            self.trait_widgets[f"bg_{bg_name}"] = trait_row
            bg_flow.append(trait_row)
        
        section.append(bg_flow)
        return section
    
    def _create_virtues_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Virtues & Path"))
        
        # Path selection row
        path_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        path_label = Gtk.Label(label="Path:")
        path_label.set_width_chars(12)
        path_label.set_xalign(0)
        self.path_combo = Gtk.ComboBoxText()
        for path_name in sorted(PATHS.keys()):
            self.path_combo.append_text(path_name)
        self.path_combo.set_active(0)  # Default to Humanity
        self.path_combo.set_hexpand(True)
        self.path_combo.connect("changed", self._on_path_changed)
        path_row.append(path_label)
        path_row.append(self.path_combo)
        section.append(path_row)
        
        # Path description
        self.path_desc_label = Gtk.Label(label="")
        self.path_desc_label.set_xalign(0)
        self.path_desc_label.set_wrap(True)
        self.path_desc_label.add_css_class("dim-label")
        section.append(self.path_desc_label)
        
        # Virtues grid
        virtues_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=32)
        
        # Conscience / Conviction (starts at 1 for Conscience, 0 for Conviction)
        self.conscience_label = Gtk.Label(label="Conscience:")
        self.conscience_label.set_width_chars(15)
        self.conscience_label.set_xalign(0)
        self.conscience_dots = DotRating(5, 1, 1, self._on_conscience_changed, display_max=5)
        con_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        con_box.append(self.conscience_label)
        con_box.append(self.conscience_dots)
        virtues_box.append(con_box)
        
        # Self-Control / Instinct (starts at 1 for Self-Control, 0 for Instinct)
        self.selfcontrol_label = Gtk.Label(label="Self-Control:")
        self.selfcontrol_label.set_width_chars(15)
        self.selfcontrol_label.set_xalign(0)
        self.selfcontrol_dots = DotRating(5, 1, 1, self._on_selfcontrol_changed, display_max=5)
        sc_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        sc_box.append(self.selfcontrol_label)
        sc_box.append(self.selfcontrol_dots)
        virtues_box.append(sc_box)
        
        # Courage (always starts at 0, no base dot)
        courage_label = Gtk.Label(label="Courage:")
        courage_label.set_width_chars(15)
        courage_label.set_xalign(0)
        self.courage_dots = DotRating(5, 1, 0, self._on_courage_changed, display_max=5)
        cour_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        cour_box.append(courage_label)
        cour_box.append(self.courage_dots)
        virtues_box.append(cour_box)
        
        section.append(virtues_box)
        return section
    
    def _create_core_traits_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Core Traits"))
        
        # Humanity / Path
        humanity_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.humanity_label = Gtk.Label(label="Humanity:")
        self.humanity_label.set_width_chars(15)
        self.humanity_label.set_xalign(0)
        self.humanity_dots = DotRating(10, 7, 1, self._on_humanity_changed, display_max=10)
        humanity_row.append(self.humanity_label)
        humanity_row.append(self.humanity_dots)
        section.append(humanity_row)
        
        # Willpower
        will_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        will_label = Gtk.Label(label="Willpower:")
        will_label.set_width_chars(15)
        will_label.set_xalign(0)
        self.willpower_dots = DotRating(10, 1, 1, self._on_willpower_changed, display_max=10)
        will_row.append(will_label)
        will_row.append(self.willpower_dots)
        section.append(will_row)
        
        # Blood Pool
        blood_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=32)
        
        pool_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        pool_label = Gtk.Label(label="Blood Pool:")
        pool_label.set_width_chars(15)
        pool_label.set_xalign(0)
        self.blood_pool_spin = Gtk.SpinButton.new_with_range(0, 50, 1)
        self.blood_pool_spin.connect("value-changed", self._on_blood_pool_changed)
        pool_box.append(pool_label)
        pool_box.append(self.blood_pool_spin)
        blood_row.append(pool_box)
        
        max_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.blood_max_label = Gtk.Label(label="Max: 10")
        self.blood_per_turn_label = Gtk.Label(label="Per Turn: 1")
        max_box.append(self.blood_max_label)
        max_box.append(self.blood_per_turn_label)
        blood_row.append(max_box)
        
        section.append(blood_row)
        
        # Derangements section (dynamic, allows multiple)
        derangement_header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        derangement_label = Gtk.Label(label="Derangements:")
        derangement_label.set_xalign(0)
        derangement_label.add_css_class("heading")
        derangement_header.append(derangement_label)
        section.append(derangement_header)
        
        # Container for derangement rows
        self.derangement_container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        self.derangement_combos = []
        self._add_derangement_row()
        section.append(self.derangement_container)
        
        # Feeding restriction (for Ventrue)
        feeding_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        feeding_label = Gtk.Label(label="Feeding Restriction:")
        feeding_label.set_width_chars(18)
        feeding_label.set_xalign(0)
        self.feeding_entry = Gtk.Entry()
        self.feeding_entry.set_hexpand(True)
        self.feeding_entry.set_placeholder_text("e.g., 'Only feeds on virgins'")
        self.feeding_entry.connect("changed", self._on_feeding_changed)
        feeding_box.append(feeding_label)
        feeding_box.append(self.feeding_entry)
        section.append(feeding_box)
        
        return section
    
    def _add_derangement_row(self, initial_value: str = ""):
        """Add a new derangement selection row."""
        row_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        
        combo = Gtk.ComboBoxText()
        combo.append_text("")
        for d in sorted(DERANGEMENTS):
            combo.append_text(d)
        combo.set_hexpand(True)
        combo.connect("changed", self._on_derangement_row_changed, len(self.derangement_combos))
        
        if initial_value:
            model = combo.get_model()
            for i, row in enumerate(model):
                if row[0] == initial_value:
                    combo.set_active(i)
                    break
        else:
            combo.set_active(0)
        
        row_box.append(combo)
        self.derangement_combos.append(combo)
        self.derangement_container.append(row_box)
    
    def _on_derangement_row_changed(self, combo, row_index):
        """Handle derangement selection change."""
        if self._updating or not self.character:
            return
        
        selected = combo.get_active_text() or ""
        
        # Update character's derangements list
        self._update_character_derangements()
        
        # If this is the last combo and it has a selection, add a new row
        if row_index == len(self.derangement_combos) - 1 and selected:
            self._add_derangement_row()
        
        self.app.update_tracker()
    
    def _update_character_derangements(self):
        """Update the character's derangements list from combo boxes."""
        if not self.character:
            return
        
        derangements = []
        for combo in self.derangement_combos:
            text = combo.get_active_text()
            if text:
                derangements.append(text)
        
        self.character.derangements = derangements
        # Keep legacy single derangement field for compatibility
        self.character.derangement = derangements[0] if derangements else ""
    
    def _create_merits_flaws_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Merits & Flaws"))
        
        notebook = Gtk.Notebook()
        
        # Merits tab
        merits_scroll = Gtk.ScrolledWindow()
        merits_scroll.set_min_content_height(200)
        merits_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        merits_box.set_margin_start(8)
        merits_box.set_margin_end(8)
        merits_box.set_margin_top(8)
        
        self.merit_checks = {}
        for category, merits in MERITS.items():
            cat_label = Gtk.Label(label=category)
            cat_label.add_css_class("heading")
            cat_label.set_xalign(0)
            merits_box.append(cat_label)
            
            for merit_name, merit_data in merits.items():
                check_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
                check = Gtk.CheckButton(label=f"{merit_name} ({merit_data['cost']} pts)")
                check.set_tooltip_text(merit_data['description'])
                check.connect("toggled", self._on_merit_toggled, merit_name, merit_data['cost'])
                self.merit_checks[merit_name] = check
                check_row.append(check)
                merits_box.append(check_row)
        
        merits_scroll.set_child(merits_box)
        notebook.append_page(merits_scroll, Gtk.Label(label="Merits"))
        
        # Flaws tab
        flaws_scroll = Gtk.ScrolledWindow()
        flaws_scroll.set_min_content_height(200)
        flaws_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        flaws_box.set_margin_start(8)
        flaws_box.set_margin_end(8)
        flaws_box.set_margin_top(8)
        
        self.flaw_checks = {}
        for category, flaws in FLAWS.items():
            cat_label = Gtk.Label(label=category)
            cat_label.add_css_class("heading")
            cat_label.set_xalign(0)
            flaws_box.append(cat_label)
            
            for flaw_name, flaw_data in flaws.items():
                check_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
                check = Gtk.CheckButton(label=f"{flaw_name} ({flaw_data['bonus']} pts)")
                check.set_tooltip_text(flaw_data['description'])
                check.connect("toggled", self._on_flaw_toggled, flaw_name, flaw_data['bonus'])
                self.flaw_checks[flaw_name] = check
                check_row.append(check)
                flaws_box.append(check_row)
        
        flaws_scroll.set_child(flaws_box)
        notebook.append_page(flaws_scroll, Gtk.Label(label="Flaws"))
        
        section.append(notebook)
        return section
    
    def _create_notes_section(self) -> Gtk.Box:
        section = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        section.append(self._create_section_header("Notes"))
        
        # Haven
        haven_label = Gtk.Label(label="Haven:")
        haven_label.set_xalign(0)
        section.append(haven_label)
        
        self.haven_text = Gtk.TextView()
        self.haven_text.set_wrap_mode(Gtk.WrapMode.WORD)
        self.haven_text.get_buffer().connect("changed", self._on_haven_changed)
        
        haven_frame = Gtk.Frame()
        haven_frame.set_child(self.haven_text)
        haven_frame.set_size_request(-1, 60)
        section.append(haven_frame)
        
        # Description
        desc_label = Gtk.Label(label="Description:")
        desc_label.set_xalign(0)
        section.append(desc_label)
        
        self.description_text = Gtk.TextView()
        self.description_text.set_wrap_mode(Gtk.WrapMode.WORD)
        self.description_text.get_buffer().connect("changed", self._on_description_changed)
        
        desc_frame = Gtk.Frame()
        desc_frame.set_child(self.description_text)
        desc_frame.set_size_request(-1, 80)
        section.append(desc_frame)
        
        # Notes
        notes_label = Gtk.Label(label="Notes:")
        notes_label.set_xalign(0)
        section.append(notes_label)
        
        self.notes_text = Gtk.TextView()
        self.notes_text.set_wrap_mode(Gtk.WrapMode.WORD)
        self.notes_text.get_buffer().connect("changed", self._on_notes_changed)
        
        notes_frame = Gtk.Frame()
        notes_frame.set_child(self.notes_text)
        notes_frame.set_size_request(-1, 100)
        section.append(notes_frame)
        
        return section
    
    # Event handlers
    def _on_identity_changed(self, widget, field):
        if self._updating or not self.character:
            return
        
        if field == "name":
            self.character.name = widget.get_text()
        elif field == "player":
            self.character.player = widget.get_text()
        elif field == "chronicle":
            self.character.chronicle = widget.get_text()
        elif field == "concept":
            self.character.concept = widget.get_active_text() or ""
        elif field == "sire":
            self.character.sire = widget.get_text()
        elif field == "sect":
            self.character.sect = widget.get_active_text() or ""
        elif field == "nature":
            self.character.nature = widget.get_active_text() or ""
        elif field == "demeanor":
            self.character.demeanor = widget.get_active_text() or ""
        
        self.app.update_tracker()
    
    def _on_clan_changed(self, widget):
        if self._updating or not self.character:
            return
        
        clan = widget.get_active_text() or ""
        self.character.set_clan(clan)
        
        # Update clan disciplines display
        if clan and clan in CLANS:
            clan_data = CLANS[clan]
            discs = clan_data.get("disciplines", [])
            self.clan_disc_label.set_label(f"Clan Disciplines: {', '.join(discs) if discs else 'Any'}")
            self.weakness_label.set_label(clan_data.get("weakness", ""))
            
            # Set default sect
            self._updating = True
            self._set_combo_text(self.sect_combo, clan_data.get("sect", ""))
            self._updating = False
        else:
            self.clan_disc_label.set_label("Clan Disciplines: None selected")
            self.weakness_label.set_label("")
        
        # Update Appearance for Nosferatu
        if clan == "Nosferatu":
            attr_widget = self.trait_widgets.get("attr_Appearance")
            if attr_widget:
                attr_widget.set_value(0)
        
        self.app.update_tracker()
    
    def _on_generation_changed(self, widget):
        if self._updating or not self.character:
            return
        
        # When user changes generation, we need to adjust base generation
        # to account for Generation background
        new_effective = int(widget.get_value())
        gen_bg = self.character.backgrounds.get("Generation", 0)
        new_base = new_effective + gen_bg
        
        # Clamp base generation to valid range
        new_base = max(4, min(15, new_base))
        
        self.character.generation = new_base
        self._update_effective_generation()
        
        self.app.update_tracker()
    
    def _update_effective_generation(self):
        """Update effective generation display and all generation-based traits."""
        if not self.character:
            return
        
        self.character._update_generation_traits()
        
        # Update generation spin button to show effective generation
        effective = self.character.effective_generation
        self._updating = True
        self.generation_spin.set_value(effective)
        self._updating = False
        
        # Update blood pool display
        self.blood_pool_spin.set_range(0, self.character.blood_pool_max)
        self.blood_max_label.set_label(f"Max: {self.character.blood_pool_max}")
        self.blood_per_turn_label.set_label(f"Per Turn: {self.character.blood_per_turn}")
        
        # Update trait maximums based on effective generation
        self._update_trait_maximums()
    
    def _update_trait_maximums(self):
        """Update all trait maximum dots based on character's generation."""
        if not self.character:
            return
        
        trait_max = self.character.trait_max
        
        # Update attribute maximums
        for key, widget in self.trait_widgets.items():
            if key.startswith("attr_"):
                widget.set_max_dots(trait_max)
            elif key.startswith("ability_"):
                widget.set_max_dots(trait_max)
            elif key.startswith("disc_"):
                widget.set_max_dots(trait_max)
            elif key.startswith("bg_"):
                widget.set_max_dots(trait_max)
    
    def _on_attr_priority_changed(self, widget, category):
        if self._updating or not self.character:
            return
        
        text = widget.get_active_text()
        priority = text.lower() if text and text != "—" else None
        self.character.attribute_priorities[category] = priority
        self._update_attr_priority_options()
        self.app.update_tracker()
    
    def _on_ability_priority_changed(self, widget, category):
        if self._updating or not self.character:
            return
        
        text = widget.get_active_text()
        priority = text.lower() if text and text != "—" else None
        self.character.ability_priorities[category] = priority
        self._update_ability_priority_options()
        self.app.update_tracker()
    
    def _update_attr_priority_options(self):
        if self._updating or not self.character:
            return
        
        self._updating = True
        
        selected = {}
        for cat, combo in self.attr_priority_combos.items():
            text = combo.get_active_text()
            if text and text != "—":
                selected[cat] = text.lower()
        
        for cat, combo in self.attr_priority_combos.items():
            current_selection = selected.get(cat)
            used_by_others = [p for c, p in selected.items() if c != cat]
            
            combo.remove_all()
            combo.append_text("—")
            
            for priority in ["primary", "secondary", "tertiary"]:
                if priority not in used_by_others:
                    combo.append_text(priority.capitalize())
            
            if current_selection:
                model = combo.get_model()
                for i, row in enumerate(model):
                    if row[0] and row[0].lower() == current_selection:
                        combo.set_active(i)
                        break
            else:
                combo.set_active(0)
        
        self._updating = False
    
    def _update_ability_priority_options(self):
        if self._updating or not self.character:
            return
        
        self._updating = True
        
        selected = {}
        for cat, combo in self.ability_priority_combos.items():
            text = combo.get_active_text()
            if text and text != "—":
                selected[cat] = text.lower()
        
        for cat, combo in self.ability_priority_combos.items():
            current_selection = selected.get(cat)
            used_by_others = [p for c, p in selected.items() if c != cat]
            
            combo.remove_all()
            combo.append_text("—")
            
            for priority in ["primary", "secondary", "tertiary"]:
                if priority not in used_by_others:
                    combo.append_text(priority.capitalize())
            
            if current_selection:
                model = combo.get_model()
                for i, row in enumerate(model):
                    if row[0] and row[0].lower() == current_selection:
                        combo.set_active(i)
                        break
            else:
                combo.set_active(0)
        
        self._updating = False
    
    def _on_attribute_changed(self, name, value):
        if self._updating or not self.character:
            return
        self.character.attributes[name] = value
        self.app.update_tracker()
    
    def _on_ability_changed(self, name, value):
        if self._updating or not self.character:
            return
        if value > 0:
            self.character.abilities[name] = value
        elif name in self.character.abilities:
            del self.character.abilities[name]
        self.app.update_tracker()
    
    def _on_discipline_changed(self, name, value):
        if self._updating or not self.character:
            return
        if value > 0:
            self.character.disciplines[name] = value
        elif name in self.character.disciplines:
            del self.character.disciplines[name]
        self.app.update_tracker()
    
    def _on_background_changed(self, name, value):
        if self._updating or not self.character:
            return
        
        # If Generation background changed, maintain effective generation
        if name == "Generation":
            old_effective = self.character.effective_generation
            old_gen_bg = self.character.backgrounds.get("Generation", 0)
            
            if value > 0:
                self.character.backgrounds[name] = value
            elif name in self.character.backgrounds:
                del self.character.backgrounds[name]
            
            new_gen_bg = self.character.backgrounds.get("Generation", 0)
            
            # Adjust base generation to maintain the same effective generation
            # effective = base - gen_bg
            # base = effective + gen_bg
            # So: new_base = old_effective + new_gen_bg
            new_base = old_effective + new_gen_bg
            new_base = max(4, min(15, new_base))  # Clamp to valid range
            self.character.generation = new_base
        else:
            if value > 0:
                self.character.backgrounds[name] = value
            elif name in self.character.backgrounds:
                del self.character.backgrounds[name]
        
        # Update effective generation display
        if name == "Generation":
            self._update_effective_generation()
        
        self.app.update_tracker()
    
    def _on_path_changed(self, widget):
        """Handle path selection change - updates virtue labels and minimums."""
        if self._updating or not self.character:
            return
        
        path_name = widget.get_active_text() or "Humanity"
        path_data = PATHS.get(path_name, PATHS["Humanity"])
        virtues = path_data.get("virtues", ["Conscience", "Self-Control"])
        
        # Update character
        self.character.path_name = path_name
        uses_conviction = "Conviction" in virtues
        uses_instinct = "Instinct" in virtues
        self.character.uses_path_virtues = uses_conviction or uses_instinct
        
        # Update path description
        self.path_desc_label.set_label(path_data.get("description", ""))
        
        # Update humanity label
        if path_name == "Humanity":
            self.humanity_label.set_label("Humanity:")
        else:
            self.humanity_label.set_label(f"{path_name}:")
        
        # Update virtue labels and minimums based on path virtues
        if uses_conviction:
            self.conscience_label.set_label("Conviction:")
            # Conviction starts at 0 (no base dot)
            self.conscience_dots.set_min_dots(0)
            if self.conscience_dots.get_value() == 1:
                self.conscience_dots.set_value(0)
                self.character.conscience = 0
        else:
            self.conscience_label.set_label("Conscience:")
            # Conscience starts at 1 (base dot)
            self.conscience_dots.set_min_dots(1)
            if self.conscience_dots.get_value() == 0:
                self.conscience_dots.set_value(1)
                self.character.conscience = 1
        
        if uses_instinct:
            self.selfcontrol_label.set_label("Instinct:")
            # Instinct starts at 0 (no base dot)
            self.selfcontrol_dots.set_min_dots(0)
            if self.selfcontrol_dots.get_value() == 1:
                self.selfcontrol_dots.set_value(0)
                self.character.self_control = 0
        else:
            self.selfcontrol_label.set_label("Self-Control:")
            # Self-Control starts at 1 (base dot)
            self.selfcontrol_dots.set_min_dots(1)
            if self.selfcontrol_dots.get_value() == 0:
                self.selfcontrol_dots.set_value(1)
                self.character.self_control = 1
        
        # Recalculate humanity/path rating
        self.character.humanity = self.character.calculate_humanity()
        self._updating = True
        self.humanity_dots.set_value(self.character.humanity)
        self._updating = False
        
        self.app.update_tracker()
    
    def _on_conscience_changed(self, value):
        if self._updating or not self.character:
            return
        self.character.conscience = value
        # Update humanity
        if not self.character.uses_path_virtues:
            self.character.humanity = self.character.calculate_humanity()
            self._updating = True
            self.humanity_dots.set_value(self.character.humanity)
            self._updating = False
        self.app.update_tracker()
    
    def _on_selfcontrol_changed(self, value):
        if self._updating or not self.character:
            return
        self.character.self_control = value
        # Update humanity
        if not self.character.uses_path_virtues:
            self.character.humanity = self.character.calculate_humanity()
            self._updating = True
            self.humanity_dots.set_value(self.character.humanity)
            self._updating = False
        self.app.update_tracker()
    
    def _on_courage_changed(self, value):
        if self._updating or not self.character:
            return
        self.character.courage = value
        # Update willpower
        self.character.willpower = self.character.calculate_willpower()
        self.character.willpower_current = self.character.willpower
        self._updating = True
        self.willpower_dots.set_value(self.character.willpower)
        self._updating = False
        self.app.update_tracker()
    
    def _on_humanity_changed(self, value):
        if self._updating or not self.character:
            return
        self.character.humanity = value
        self.app.update_tracker()
    
    def _on_willpower_changed(self, value):
        if self._updating or not self.character:
            return
        self.character.willpower = value
        self.character.willpower_current = min(self.character.willpower_current, value)
        self.app.update_tracker()
    
    def _on_blood_pool_changed(self, widget):
        if self._updating or not self.character:
            return
        self.character.blood_pool = int(widget.get_value())
        self.app.update_tracker()
    
    
    def _on_feeding_changed(self, widget):
        if self._updating or not self.character:
            return
        self.character.feeding_restriction = widget.get_text()
        self.app.update_tracker()
    
    def _on_merit_toggled(self, widget, name, cost):
        if self._updating or not self.character:
            return
        if widget.get_active():
            self.character.merits[name] = cost
        elif name in self.character.merits:
            del self.character.merits[name]
        self.app.update_tracker()
    
    def _on_flaw_toggled(self, widget, name, bonus):
        if self._updating or not self.character:
            return
        if widget.get_active():
            self.character.flaws[name] = bonus
        elif name in self.character.flaws:
            del self.character.flaws[name]
        self.app.update_tracker()
    
    def _on_haven_changed(self, buffer):
        if self._updating or not self.character:
            return
        start, end = buffer.get_bounds()
        self.character.haven = buffer.get_text(start, end, False)
    
    def _on_description_changed(self, buffer):
        if self._updating or not self.character:
            return
        start, end = buffer.get_bounds()
        self.character.description = buffer.get_text(start, end, False)
    
    def _on_notes_changed(self, buffer):
        if self._updating or not self.character:
            return
        start, end = buffer.get_bounds()
        self.character.notes = buffer.get_text(start, end, False)
    
    def load_character(self, character: Character):
        """Load a character into the editor."""
        self._updating = True
        self.character = character
        
        # Identity
        self.name_entry.set_text(character.name)
        self.player_entry.set_text(character.player)
        self.chronicle_entry.set_text(character.chronicle)
        self.sire_entry.set_text(character.sire)
        
        # Set combo boxes
        self._set_combo_text(self.concept_combo, character.concept)
        self._set_combo_text(self.clan_combo, character.clan)
        self._set_combo_text(self.sect_combo, character.sect)
        self._set_combo_text(self.nature_combo, character.nature)
        self._set_combo_text(self.demeanor_combo, character.demeanor)
        
        # Generation - show effective generation
        self._updating = True
        self.generation_spin.set_value(character.effective_generation)
        self._updating = False
        self._update_effective_generation()
        
        # Update clan info
        if character.clan and character.clan in CLANS:
            clan_data = CLANS[character.clan]
            discs = clan_data.get("disciplines", [])
            self.clan_disc_label.set_label(f"Clan Disciplines: {', '.join(discs) if discs else 'Any'}")
            self.weakness_label.set_label(clan_data.get("weakness", ""))
        
        # Priorities
        priority_map = {"primary": 1, "secondary": 2, "tertiary": 3}
        for cat, priority in character.attribute_priorities.items():
            combo = self.attr_priority_combos.get(cat)
            if combo:
                combo.set_active(priority_map.get(priority, 0))
        
        for cat, priority in character.ability_priorities.items():
            combo = self.ability_priority_combos.get(cat)
            if combo:
                combo.set_active(priority_map.get(priority, 0))
        
        # Attributes
        for attr, value in character.attributes.items():
            widget = self.trait_widgets.get(f"attr_{attr}")
            if widget:
                widget.set_value(value)
        
        # Abilities
        for key, widget in self.trait_widgets.items():
            if key.startswith("ability_"):
                ability = key[8:]
                widget.set_value(character.abilities.get(ability, 0))
        
        # Disciplines
        for key, widget in self.trait_widgets.items():
            if key.startswith("disc_"):
                disc = key[5:]
                widget.set_value(character.disciplines.get(disc, 0))
        
        # Backgrounds
        for key, widget in self.trait_widgets.items():
            if key.startswith("bg_"):
                bg = key[3:]
                widget.set_value(character.backgrounds.get(bg, 0))
        
        # Path and Virtues
        self._set_combo_text(self.path_combo, character.path_name)
        path_data = PATHS.get(character.path_name, PATHS["Humanity"])
        self.path_desc_label.set_label(path_data.get("description", ""))
        
        virtues = path_data.get("virtues", ["Conscience", "Self-Control"])
        uses_conviction = "Conviction" in virtues
        uses_instinct = "Instinct" in virtues
        
        if uses_conviction:
            self.conscience_label.set_label("Conviction:")
            self.conscience_dots.set_min_dots(0)
        else:
            self.conscience_label.set_label("Conscience:")
            self.conscience_dots.set_min_dots(1)
        
        if uses_instinct:
            self.selfcontrol_label.set_label("Instinct:")
            self.selfcontrol_dots.set_min_dots(0)
        else:
            self.selfcontrol_label.set_label("Self-Control:")
            self.selfcontrol_dots.set_min_dots(1)
        
        self.conscience_dots.set_value(character.conscience)
        self.selfcontrol_dots.set_value(character.self_control)
        self.courage_dots.set_value(character.courage)
        
        # Core traits
        if character.path_name == "Humanity":
            self.humanity_label.set_label("Humanity:")
        else:
            self.humanity_label.set_label(f"{character.path_name}:")
        
        self.humanity_dots.set_value(character.humanity)
        self.willpower_dots.set_value(character.willpower)
        self.blood_pool_spin.set_range(0, character.blood_pool_max)
        self.blood_pool_spin.set_value(character.blood_pool)
        self.blood_max_label.set_label(f"Max: {character.blood_pool_max}")
        self.blood_per_turn_label.set_label(f"Per Turn: {character.blood_per_turn}")
        
        # Derangements - clear existing and add for each in list
        while len(self.derangement_combos) > 0:
            # Remove all existing derangement rows
            child = self.derangement_container.get_first_child()
            if child:
                self.derangement_container.remove(child)
            self.derangement_combos.pop()
        
        # Add rows for existing derangements
        derangements = getattr(character, 'derangements', [])
        if not derangements and character.derangement:
            # Legacy single derangement support
            derangements = [character.derangement]
        
        if derangements:
            for d in derangements:
                self._add_derangement_row(d)
        # Always add one empty row at the end
        self._add_derangement_row()
        
        # Feeding restriction
        self.feeding_entry.set_text(character.feeding_restriction)
        
        # Update trait maximums based on generation
        self._update_trait_maximums()
        
        # Merits and Flaws
        for name, check in self.merit_checks.items():
            check.set_active(name in character.merits)
        
        for name, check in self.flaw_checks.items():
            check.set_active(name in character.flaws)
        
        # Notes
        self.haven_text.get_buffer().set_text(character.haven)
        self.description_text.get_buffer().set_text(character.description)
        self.notes_text.get_buffer().set_text(character.notes)
        
        self._updating = False
    
    def _set_combo_text(self, combo, text):
        """Set combo box to show specific text."""
        model = combo.get_model()
        if model is None:
            return
        for i, row in enumerate(model):
            if row[0] == text:
                combo.set_active(i)
                return
        combo.set_active(0)


class ProgressTracker(Gtk.Box):
    """Right sidebar showing progress through character creation."""
    
    def __init__(self, app):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.app = app
        self.set_margin_start(12)
        self.set_margin_end(12)
        self.set_margin_top(12)
        self.set_margin_bottom(12)
        
        # Mode header
        self.mode_label = Gtk.Label(label="Creation Mode")
        self.mode_label.add_css_class("title-3")
        self.append(self.mode_label)
        
        # Mode switch button
        self.mode_button = Gtk.Button(label="Advance to Freebie Mode")
        self.mode_button.connect("clicked", self._on_mode_advance)
        self.append(self.mode_button)
        
        self.append(Gtk.Separator())
        
        # Progress content
        self.progress_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        self.append(self.progress_box)
        
        # XP tracker
        self.xp_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.xp_label = Gtk.Label()
        self.xp_label.set_xalign(0)
        self.xp_box.append(self.xp_label)
        
        xp_entry_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        xp_entry_label = Gtk.Label(label="Add XP:")
        self.xp_entry = Gtk.SpinButton.new_with_range(0, 1000, 1)
        xp_add_btn = Gtk.Button(label="Add")
        xp_add_btn.connect("clicked", self._on_add_xp)
        xp_entry_box.append(xp_entry_label)
        xp_entry_box.append(self.xp_entry)
        xp_entry_box.append(xp_add_btn)
        self.xp_box.append(xp_entry_box)
        
        self.xp_box.set_visible(False)
        self.append(self.xp_box)
    
    def _on_mode_advance(self, button):
        if not self.app.current_character:
            return
        
        char = self.app.current_character
        
        if char.creation_mode == "creation":
            char.creation_mode = "freebie"
            self.mode_button.set_label("Advance to XP Mode")
        elif char.creation_mode == "freebie":
            char.creation_mode = "xp"
            self.mode_button.set_label("(In XP Mode)")
            self.mode_button.set_sensitive(False)
        
        self.update()
    
    def _on_add_xp(self, button):
        if not self.app.current_character:
            return
        
        amount = int(self.xp_entry.get_value())
        if amount > 0:
            self.app.current_character.experience_total += amount
            self.xp_entry.set_value(0)
            self.update()
    
    def update(self):
        """Update the tracker display."""
        while child := self.progress_box.get_first_child():
            self.progress_box.remove(child)
        
        if not self.app.current_character:
            return
        
        char = self.app.current_character
        
        mode_names = {"creation": "Creation Mode", "freebie": "Freebie Point Mode", "xp": "Experience Mode"}
        self.mode_label.set_label(mode_names.get(char.creation_mode, "Unknown"))
        
        if char.creation_mode == "creation":
            self._show_creation_progress(char)
            self.mode_button.set_label("Advance to Freebie Mode")
            self.mode_button.set_sensitive(True)
            self.xp_box.set_visible(False)
        elif char.creation_mode == "freebie":
            self._show_freebie_progress(char)
            self.mode_button.set_label("Advance to XP Mode")
            self.mode_button.set_sensitive(True)
            self.xp_box.set_visible(False)
        elif char.creation_mode == "xp":
            self._show_xp_progress(char)
            self.mode_button.set_label("(In XP Mode)")
            self.mode_button.set_sensitive(False)
            self.xp_box.set_visible(True)
    
    def _show_creation_progress(self, char: Character):
        """Show creation mode progress."""
        remaining = char.get_creation_dots_remaining()
        
        # Attributes
        header = Gtk.Label(label="Attributes (7/5/3)")
        header.add_css_class("heading")
        header.set_xalign(0)
        self.progress_box.append(header)
        
        for category in ["Physical", "Social", "Mental"]:
            priority = char.attribute_priorities.get(category)
            priority_str = f" ({priority})" if priority else ""
            dots = remaining["attributes"][category]
            color = "success" if dots == 0 else ("warning" if dots > 0 else "error")
            
            label = Gtk.Label(label=f"  {category}{priority_str}: {dots}")
            label.set_xalign(0)
            label.add_css_class(color)
            self.progress_box.append(label)
        
        self.progress_box.append(Gtk.Separator())
        
        # Abilities
        header = Gtk.Label(label="Abilities (13/9/5)")
        header.add_css_class("heading")
        header.set_xalign(0)
        self.progress_box.append(header)
        
        for category in ["Talents", "Skills", "Knowledges"]:
            priority = char.ability_priorities.get(category)
            priority_str = f" ({priority})" if priority else ""
            dots = remaining["abilities"][category]
            color = "success" if dots == 0 else ("warning" if dots > 0 else "error")
            
            label = Gtk.Label(label=f"  {category}{priority_str}: {dots}")
            label.set_xalign(0)
            label.add_css_class(color)
            self.progress_box.append(label)
        
        self.progress_box.append(Gtk.Separator())
        
        # Disciplines
        disc_dots = remaining["disciplines"]
        disc_color = "success" if disc_dots == 0 else ("warning" if disc_dots > 0 else "error")
        disc_label = Gtk.Label(label=f"Disciplines (3): {disc_dots}")
        disc_label.set_xalign(0)
        disc_label.add_css_class(disc_color)
        self.progress_box.append(disc_label)
        
        # Backgrounds
        bg_dots = remaining["backgrounds"]
        bg_color = "success" if bg_dots == 0 else ("warning" if bg_dots > 0 else "error")
        bg_label = Gtk.Label(label=f"Backgrounds (5): {bg_dots}")
        bg_label.set_xalign(0)
        bg_label.add_css_class(bg_color)
        self.progress_box.append(bg_label)
        
        # Virtues
        virtue_dots = remaining["virtues"]
        virtue_color = "success" if virtue_dots == 0 else ("warning" if virtue_dots > 0 else "error")
        virtue_label = Gtk.Label(label=f"Virtues (7): {virtue_dots}")
        virtue_label.set_xalign(0)
        virtue_label.add_css_class(virtue_color)
        self.progress_box.append(virtue_label)
        
        # Clan check
        if not char.clan:
            clan_label = Gtk.Label(label="⚠ No Clan Selected")
            clan_label.set_xalign(0)
            clan_label.add_css_class("warning")
            self.progress_box.append(clan_label)
    
    def _show_freebie_progress(self, char: Character):
        """Show freebie point mode progress."""
        available = char.freebie_points_available
        total = char.freebie_points_total
        
        avail_color = "success" if available >= 0 else "error"
        header = Gtk.Label(label=f"Freebie Points: {available}/{total}")
        header.add_css_class("heading")
        header.add_css_class(avail_color)
        header.set_xalign(0)
        self.progress_box.append(header)
        
        base_label = Gtk.Label(label=f"  Base: {CREATION_RULES['freebie_points']}")
        base_label.set_xalign(0)
        self.progress_box.append(base_label)
        
        flaw_bonus = min(sum(char.flaws.values()), CREATION_RULES["max_flaw_points"])
        flaw_label = Gtk.Label(label=f"  Flaws (bonus): +{flaw_bonus}")
        flaw_label.set_xalign(0)
        flaw_label.add_css_class("success")
        self.progress_box.append(flaw_label)
        
        merit_cost = char.merit_costs
        merit_label = Gtk.Label(label=f"  Merits (cost): -{merit_cost}")
        merit_label.set_xalign(0)
        if merit_cost > 0:
            merit_label.add_css_class("warning")
        self.progress_box.append(merit_label)
        
        self.progress_box.append(Gtk.Separator())
        
        ref_header = Gtk.Label(label="Freebie Costs:")
        ref_header.add_css_class("heading")
        ref_header.set_xalign(0)
        self.progress_box.append(ref_header)
        
        costs = [
            ("Attribute", FREEBIE_COSTS["attribute"]),
            ("Ability", FREEBIE_COSTS["ability"]),
            ("Discipline", FREEBIE_COSTS["discipline"]),
            ("Background", FREEBIE_COSTS["background"]),
            ("Virtue", FREEBIE_COSTS["virtue"]),
            ("Willpower", FREEBIE_COSTS["willpower"]),
        ]
        
        for name, cost in costs:
            label = Gtk.Label(label=f"  {name}: {cost}/dot")
            label.set_xalign(0)
            self.progress_box.append(label)
    
    def _show_xp_progress(self, char: Character):
        """Show XP mode progress."""
        self.xp_label.set_label(
            f"Total XP: {char.experience_total}\n"
            f"Spent: {char.experience_spent}\n"
            f"Available: {char.experience_available}"
        )
        
        header = Gtk.Label(label="XP Costs:")
        header.add_css_class("heading")
        header.set_xalign(0)
        self.progress_box.append(header)
        
        costs = [
            ("New Ability", str(EXPERIENCE_COSTS["new_ability"])),
            ("New Discipline", str(EXPERIENCE_COSTS["new_discipline"])),
            ("Attribute", f"current × {EXPERIENCE_COSTS['attribute']}"),
            ("Ability", f"current × {EXPERIENCE_COSTS['ability']}"),
            ("Clan Discipline", f"current × {EXPERIENCE_COSTS['clan_discipline']}"),
            ("Other Discipline", f"current × {EXPERIENCE_COSTS['other_discipline']}"),
            ("Virtue", f"current × {EXPERIENCE_COSTS['virtue']}"),
            ("Willpower", f"current × {EXPERIENCE_COSTS['willpower']}"),
        ]
        
        for name, cost in costs:
            label = Gtk.Label(label=f"  {name}: {cost}")
            label.set_xalign(0)
            self.progress_box.append(label)


class CharacterList(Gtk.Box):
    """Left sidebar showing saved characters."""
    
    def __init__(self, app):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.app = app
        self.set_margin_start(12)
        self.set_margin_end(12)
        self.set_margin_top(12)
        self.set_margin_bottom(12)
        
        header = Gtk.Label(label="Characters")
        header.add_css_class("title-3")
        self.append(header)
        
        new_btn = Gtk.Button(label="New Character")
        new_btn.connect("clicked", self._on_new_character)
        self.append(new_btn)
        
        self.append(Gtk.Separator())
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        
        self.listbox = Gtk.ListBox()
        self.listbox.set_selection_mode(Gtk.SelectionMode.SINGLE)
        self.listbox.connect("row-selected", self._on_character_selected)
        scrolled.set_child(self.listbox)
        
        self.append(scrolled)
        
        refresh_btn = Gtk.Button(label="Refresh")
        refresh_btn.connect("clicked", lambda b: self.refresh_list())
        self.append(refresh_btn)
    
    def _on_new_character(self, button):
        self.app.new_character()
    
    def _on_character_selected(self, listbox, row):
        if row is None:
            return
        
        filepath = row.filepath
        self.app.load_character(filepath)
    
    def refresh_list(self):
        """Refresh the character list from the save directory."""
        while child := self.listbox.get_first_child():
            self.listbox.remove(child)
        
        save_dir = self.app.save_directory
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
            return
        
        for filename in sorted(os.listdir(save_dir)):
            if filename.endswith(".md"):
                filepath = os.path.join(save_dir, filename)
                
                try:
                    char = Character.load_from_markdown(filepath)
                    name = char.name
                    clan = char.clan or "Unknown"
                except:
                    name = filename[:-3]
                    clan = "Unknown"
                
                row = Gtk.ListBoxRow()
                row.filepath = filepath
                
                box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
                box.set_margin_start(4)
                box.set_margin_end(4)
                box.set_margin_top(4)
                box.set_margin_bottom(4)
                
                name_label = Gtk.Label(label=name)
                name_label.set_xalign(0)
                name_label.add_css_class("heading")
                box.append(name_label)
                
                clan_label = Gtk.Label(label=clan)
                clan_label.set_xalign(0)
                clan_label.add_css_class("dim-label")
                box.append(clan_label)
                
                row.set_child(box)
                self.listbox.append(row)


class AutarkisApp(Adw.Application):
    """Main application class."""
    
    def __init__(self):
        super().__init__(application_id="org.autarkis.Autarkis",
                        flags=Gio.ApplicationFlags.FLAGS_NONE)
        
        self.current_character = None
        self.current_filepath = None
        
        self.save_directory = os.path.expanduser("~/.local/share/autarkis/characters")
        os.makedirs(self.save_directory, exist_ok=True)
        
        self.connect("activate", self.on_activate)
    
    def on_activate(self, app):
        self.win = Adw.ApplicationWindow(application=app)
        self.win.set_title("Autarkis - Vampire: The Masquerade 20th Anniversary Edition")
        self.win.set_default_size(1400, 900)
        
        self._apply_css()
        
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        header = Adw.HeaderBar()
        
        save_btn = Gtk.Button(label="Save")
        save_btn.connect("clicked", self._on_save)
        header.pack_start(save_btn)
        
        export_btn = Gtk.Button(label="Export TXT")
        export_btn.connect("clicked", self._on_export)
        header.pack_end(export_btn)
        
        main_box.append(header)
        
        paned_outer = Gtk.Paned(orientation=Gtk.Orientation.HORIZONTAL)
        paned_outer.set_vexpand(True)
        
        self.char_list = CharacterList(self)
        self.char_list.set_size_request(200, -1)
        
        left_frame = Gtk.Frame()
        left_frame.set_child(self.char_list)
        paned_outer.set_start_child(left_frame)
        paned_outer.set_shrink_start_child(False)
        
        paned_inner = Gtk.Paned(orientation=Gtk.Orientation.HORIZONTAL)
        
        self.editor = CharacterEditor(self)
        
        center_frame = Gtk.Frame()
        center_frame.set_child(self.editor)
        center_frame.set_hexpand(True)
        paned_inner.set_start_child(center_frame)
        paned_inner.set_shrink_start_child(False)
        
        self.tracker = ProgressTracker(self)
        self.tracker.set_size_request(250, -1)
        
        right_frame = Gtk.Frame()
        right_frame.set_child(self.tracker)
        paned_inner.set_end_child(right_frame)
        paned_inner.set_shrink_end_child(False)
        
        paned_outer.set_end_child(paned_inner)
        paned_outer.set_shrink_end_child(False)
        
        main_box.append(paned_outer)
        
        self.win.set_content(main_box)
        
        self.char_list.refresh_list()
        self.new_character()
        
        self.win.present()
    
    def _apply_css(self):
        """Apply custom CSS styling."""
        css = b"""
        .title-2 {
            font-size: 16pt;
            font-weight: bold;
        }
        .title-3 {
            font-size: 14pt;
            font-weight: bold;
        }
        .heading {
            font-weight: bold;
            margin-top: 8px;
        }
        .dot-button {
            min-width: 20px;
            min-height: 20px;
            padding: 0;
        }
        .dot-filled {
            color: #c01c28;
        }
        .dot-empty {
            color: alpha(@window_fg_color, 0.3);
        }
        .dot-disabled {
            color: alpha(@window_fg_color, 0.1);
        }
        .success {
            color: #2ec27e;
        }
        .warning {
            color: #e5a50a;
        }
        .error {
            color: #c01c28;
        }
        """
        
        provider = Gtk.CssProvider()
        provider.load_from_data(css)
        Gtk.StyleContext.add_provider_for_display(
            self.win.get_display(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )
    
    def new_character(self):
        """Create a new character."""
        self.current_character = Character()
        self.current_filepath = None
        self.editor.load_character(self.current_character)
        self.update_tracker()
    
    def load_character(self, filepath: str):
        """Load a character from file."""
        try:
            self.current_character = Character.load_from_markdown(filepath)
            self.current_filepath = filepath
            self.editor.load_character(self.current_character)
            self.update_tracker()
        except Exception as e:
            dialog = Adw.MessageDialog(
                transient_for=self.win,
                heading="Error Loading Character",
                body=str(e)
            )
            dialog.add_response("ok", "OK")
            dialog.present()
    
    def _on_save(self, button):
        """Save current character."""
        if not self.current_character:
            return
        
        if not self.current_filepath:
            safe_name = "".join(c for c in self.current_character.name if c.isalnum() or c in " -_").strip()
            if not safe_name:
                safe_name = "New Character"
            self.current_filepath = os.path.join(self.save_directory, f"{safe_name}.md")
        
        try:
            self.current_character.save_to_markdown(self.current_filepath)
            self.char_list.refresh_list()
        except Exception as e:
            dialog = Adw.MessageDialog(
                transient_for=self.win,
                heading="Error Saving Character",
                body=str(e)
            )
            dialog.add_response("ok", "OK")
            dialog.present()
    
    def _on_export(self, button):
        """Export character to TXT."""
        if not self.current_character:
            return
        
        dialog = Gtk.FileDialog()
        dialog.set_initial_name(f"{self.current_character.name}.txt")
        
        def on_save_response(dialog, result):
            try:
                file = dialog.save_finish(result)
                if file:
                    filepath = file.get_path()
                    self.current_character.export_to_text(filepath)
            except GLib.Error:
                pass
        
        dialog.save(self.win, None, on_save_response)
    
    def update_tracker(self):
        """Update the progress tracker."""
        self.tracker.update()


def main():
    """Entry point for the application."""
    app = AutarkisApp()
    app.run(None)


if __name__ == "__main__":
    main()

