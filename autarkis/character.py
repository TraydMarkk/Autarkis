"""
Character model for Vampire: The Masquerade 20th Anniversary Edition
"""

import json
import os
from datetime import datetime
from typing import Optional
from dataclasses import dataclass, field
from .data import (
    ATTRIBUTES, ABILITIES, DISCIPLINES, CLANS, BLOODLINES, BACKGROUNDS,
    CREATION_RULES, FREEBIE_COSTS, EXPERIENCE_COSTS, GENERATION_TRAITS, PATHS
)


@dataclass
class Character:
    """Represents a Vampire: The Masquerade character."""
    
    # Identity
    name: str = "New Character"
    player: str = ""
    chronicle: str = ""
    concept: str = ""
    
    # Affiliation
    clan: str = ""
    generation: int = 13
    sire: str = ""
    sect: str = ""
    
    # Archetypes
    nature: str = ""
    demeanor: str = ""
    
    # Attributes (dict of attribute name -> rating)
    attributes: dict = field(default_factory=lambda: {
        attr: 1 for category in ATTRIBUTES.values() for attr in category
    })
    
    # Priority assignments for creation mode
    attribute_priorities: dict = field(default_factory=lambda: {
        "Physical": None, "Social": None, "Mental": None
    })
    ability_priorities: dict = field(default_factory=lambda: {
        "Talents": None, "Skills": None, "Knowledges": None
    })
    
    # Abilities (dict of ability name -> rating)
    abilities: dict = field(default_factory=dict)
    
    # Specialties (dict of trait name -> list of specialties)
    specialties: dict = field(default_factory=dict)
    
    # Disciplines (dict of discipline name -> rating)
    disciplines: dict = field(default_factory=dict)
    
    # Blood Magic paths (dict of path name -> rating)
    # Format: {"category:path_name": rating}
    # Example: {"Thaumaturgy:Path of Blood": 3, "Necromancy:Sepulchre Path": 2}
    blood_magic_paths: dict = field(default_factory=dict)
    
    # Backgrounds (dict of background name -> rating)
    backgrounds: dict = field(default_factory=dict)
    
    # Virtues
    conscience: int = 1  # or Conviction
    self_control: int = 1  # or Instinct
    courage: int = 1
    uses_path_virtues: bool = False  # True if using Conviction/Instinct
    
    # Core traits
    humanity: int = 7  # or Path rating
    path_name: str = "Humanity"  # Name of Path if not Humanity
    willpower: int = 1
    willpower_current: int = 1
    blood_pool: int = 10
    blood_pool_max: int = 10
    
    # Health
    health_levels: dict = field(default_factory=lambda: {
        "Bruised": False, "Hurt": False, "Injured": False,
        "Wounded": False, "Mauled": False, "Crippled": False,
        "Incapacitated": False
    })
    
    # Clan weakness description
    clan_weakness: str = ""
    
    # Feeding restriction (for Ventrue)
    feeding_restriction: str = ""
    
    # Derangements (list for multiple derangements)
    derangements: list = field(default_factory=list)
    derangement: str = ""  # Legacy single field for compatibility
    
    # Rituals (list of ritual names)
    rituals: list = field(default_factory=list)
    
    # Merits and Flaws (dict of name -> cost/bonus)
    merits: dict = field(default_factory=dict)
    flaws: dict = field(default_factory=dict)
    
    # Experience
    experience_total: int = 0
    experience_spent: int = 0
    experience_log: list = field(default_factory=list)
    
    # Character creation tracking
    creation_mode: str = "creation"  # creation, freebie, xp
    freebie_points_spent: int = 0
    
    # Track creation values (snapshot when leaving creation mode)
    creation_attributes: dict = field(default_factory=dict)
    creation_abilities: dict = field(default_factory=dict)
    creation_disciplines: dict = field(default_factory=dict)
    creation_backgrounds: dict = field(default_factory=dict)
    creation_conscience: int = 1
    creation_self_control: int = 1
    creation_courage: int = 1
    
    # Track what was purchased with freebie points (trait_name -> dots_purchased)
    freebie_purchases: dict = field(default_factory=dict)
    
    # Metadata
    created_date: str = field(default_factory=lambda: datetime.now().isoformat())
    modified_date: str = field(default_factory=lambda: datetime.now().isoformat())
    notes: str = ""
    
    # Character description
    description: str = ""
    haven: str = ""
    
    # Homebrew settings
    allow_physical_disciplines_to_all: bool = False
    uncapped_merits_flaws: bool = False
    dark_ages_mode: bool = False
    gm_dot_forcing_mode: bool = False
    
    def __post_init__(self):
        """Initialize abilities to empty if not set."""
        if not self.abilities:
            self.abilities = {}
        if not self.disciplines:
            self.disciplines = {}
        self._update_generation_traits()
    
    @property
    def effective_generation(self) -> int:
        """Get effective generation (base generation minus Generation background dots, minus 1 if Dark Ages mode)."""
        base_gen = self.generation
        gen_bg_dots = self.backgrounds.get("Generation", 0)
        dark_ages_adjustment = 1 if self.dark_ages_mode else 0
        effective = base_gen - gen_bg_dots - dark_ages_adjustment
        # Clamp to valid range (4-15)
        return max(4, min(15, effective))
    
    def _update_generation_traits(self):
        """Update blood pool max based on effective generation."""
        gen_traits = GENERATION_TRAITS.get(self.effective_generation, (10, 1, 5))
        self.blood_pool_max = gen_traits[0]
    
    @property
    def blood_per_turn(self) -> int:
        """Get blood points usable per turn based on effective generation."""
        gen_traits = GENERATION_TRAITS.get(self.effective_generation, (10, 1, 5))
        return gen_traits[1]
    
    @property
    def trait_max(self) -> int:
        """Get maximum trait rating based on effective generation (applies to attributes, abilities, and disciplines only; backgrounds always max at 5)."""
        gen_traits = GENERATION_TRAITS.get(self.effective_generation, (10, 1, 5))
        return gen_traits[2]
    
    @property
    def attribute_max(self) -> int:
        """Get maximum attribute rating based on effective generation."""
        return self.trait_max
    
    @property
    def experience_available(self) -> int:
        """Get available experience points."""
        return self.experience_total - self.experience_spent
    
    @property
    def freebie_points_total(self) -> int:
        """Get total freebie points including flaws (flaws add points)."""
        base = CREATION_RULES["freebie_points"]
        flaw_bonus = sum(self.flaws.values())
        if not self.uncapped_merits_flaws:
            flaw_bonus = min(flaw_bonus, CREATION_RULES["max_flaw_points"])
        return base + flaw_bonus
    
    @property
    def merit_costs(self) -> int:
        """Get total cost of merits (merits cost freebie points)."""
        return sum(self.merits.values())
    
    @property
    def freebie_points_available(self) -> int:
        """Get remaining freebie points (merits subtract from available)."""
        return self.freebie_points_total - self.freebie_points_spent - self.merit_costs
    
    def get_clan_disciplines(self) -> list:
        """Get the Clan/Bloodline Disciplines for this character."""
        if not self.clan or self.clan == "Caitiff":
            return []
        # Check if it's a bloodline
        if self.clan in BLOODLINES:
            bloodline_data = BLOODLINES.get(self.clan, {})
            return bloodline_data.get("disciplines", [])
        # Otherwise it's a clan
        clan_data = CLANS.get(self.clan, {})
        return clan_data.get("disciplines", [])
    
    def is_clan_discipline(self, discipline_name: str) -> bool:
        """Check if a discipline is a Clan Discipline."""
        return discipline_name in self.get_clan_disciplines()
    
    def get_attribute_category(self, attr_name: str) -> Optional[str]:
        """Get the category for an attribute."""
        for category, attrs in ATTRIBUTES.items():
            if attr_name in attrs:
                return category
        return None
    
    def get_ability_category(self, ability_name: str) -> Optional[str]:
        """Get the category for an ability."""
        for category, abilities in ABILITIES.items():
            if ability_name in abilities:
                return category
        return None
    
    def calculate_humanity(self) -> int:
        """Calculate starting Humanity/Path rating based on the path's virtues.
        
        The path rating is always the sum of the two primary virtues:
        - For Humanity: Conscience + Self-Control
        - For Paths with Conviction: Conviction + (Self-Control or Instinct)
        - For Paths with Instinct: (Conscience or Conviction) + Instinct
        
        The conscience field stores Conscience OR Conviction (depending on path)
        The self_control field stores Self-Control OR Instinct (depending on path)
        So we always use conscience + self_control, which gives the correct rating.
        """
        return self.conscience + self.self_control
    
    def calculate_willpower(self) -> int:
        """Calculate starting Willpower (equals Courage)."""
        return self.courage
    
    def calculate_creation_dots_spent(self) -> dict:
        """Calculate dots spent in creation mode for each category."""
        result = {
            "attributes": {"Physical": 0, "Social": 0, "Mental": 0},
            "abilities": {"Talents": 0, "Skills": 0, "Knowledges": 0},
            "backgrounds": 0,
            "disciplines": 0,
            "virtues": 0
        }
        
        # Count attribute dots (minus base 1)
        for category, attrs in ATTRIBUTES.items():
            for attr in attrs:
                # Nosferatu have 0 Appearance
                base = 0 if (attr == "Appearance" and self.clan == "Nosferatu") else 1
                result["attributes"][category] += max(0, self.attributes.get(attr, 1) - base)
        
        # Count ability dots
        for ability, rating in self.abilities.items():
            category = self.get_ability_category(ability)
            if category:
                result["abilities"][category] += rating
        
        # Count background dots
        for bg, rating in self.backgrounds.items():
            result["backgrounds"] += rating
        
        # Count discipline dots
        for disc, rating in self.disciplines.items():
            result["disciplines"] += rating
        
        # Count virtue dots (all virtues start at 1, so subtract 1 from each)
        # When using path virtues, we subtract from the starting pool instead
        result["virtues"] = (self.conscience - 1) + (self.self_control - 1) + (self.courage - 1)
        
        return result
    
    def get_creation_dots_remaining(self) -> dict:
        """Get remaining dots to spend in creation mode."""
        spent = self.calculate_creation_dots_spent()
        rules = CREATION_RULES
        
        # Determine attribute allowances based on priorities
        attr_allowances = {"Physical": 0, "Social": 0, "Mental": 0}
        priority_values = {"primary": rules["attributes"]["primary"],
                         "secondary": rules["attributes"]["secondary"],
                         "tertiary": rules["attributes"]["tertiary"]}
        
        for category, priority in self.attribute_priorities.items():
            if priority:
                attr_allowances[category] = priority_values.get(priority, 0)
        
        # Determine ability allowances based on priorities
        ability_allowances = {"Talents": 0, "Skills": 0, "Knowledges": 0}
        priority_values_abilities = {"primary": rules["abilities"]["primary"],
                                    "secondary": rules["abilities"]["secondary"],
                                    "tertiary": rules["abilities"]["tertiary"]}
        
        for category, priority in self.ability_priorities.items():
            if priority:
                ability_allowances[category] = priority_values_abilities.get(priority, 0)
        
        # Dark Ages mode gives 4 discipline dots instead of 3
        discipline_allowance = 4 if self.dark_ages_mode else rules["disciplines"]
        
        # When using path virtues, subtract 1 from the pool for each path virtue used
        # Conviction replaces Conscience, Instinct replaces Self-Control
        # If one path virtue: pool = 6, if both: pool = 5
        path_virtue_count = 0
        if self.uses_path_virtues:
            # Check if using Conviction (stored in conscience field)
            # Check if using Instinct (stored in self_control field)
            # We need to check the path_name to determine which virtues are used
            # For now, we'll use uses_path_virtues flag and check if both are used
            # Actually, we need to check the path data to see which virtues it uses
            # But we can infer: if uses_path_virtues is True, at least one is used
            # Check the path data to see which virtues it uses
            path_data = PATHS.get(self.path_name, {})
            virtues = path_data.get("virtues", ["Conscience", "Self-Control"])
            uses_conviction = "Conviction" in virtues
            uses_instinct = "Instinct" in virtues
            if uses_conviction:
                path_virtue_count += 1
            if uses_instinct:
                path_virtue_count += 1
        
        virtue_allowance = rules["virtues"] - path_virtue_count
        
        return {
            "attributes": {
                cat: attr_allowances[cat] - spent["attributes"][cat]
                for cat in ATTRIBUTES.keys()
            },
            "abilities": {
                cat: ability_allowances[cat] - spent["abilities"][cat]
                for cat in ABILITIES.keys()
            },
            "backgrounds": rules["backgrounds"] - spent["backgrounds"],
            "disciplines": discipline_allowance - spent["disciplines"],
            "virtues": virtue_allowance - spent["virtues"]
        }
    
    def calculate_xp_cost_for_increase(self, trait_type: str, trait_name: str,
                                       current_rating: int) -> int:
        """Calculate XP cost to increase a trait by 1."""
        costs = EXPERIENCE_COSTS
        
        if trait_type == "attribute":
            return current_rating * costs["attribute"]
        elif trait_type == "ability":
            if current_rating == 0:
                return costs["new_ability"]
            return current_rating * costs["ability"]
        elif trait_type == "discipline":
            if current_rating == 0:
                return costs["new_discipline"]
            if self.clan == "Caitiff":
                return current_rating * costs["caitiff_discipline"]
            if self.is_clan_discipline(trait_name):
                return current_rating * costs["clan_discipline"]
            return current_rating * costs["other_discipline"]
        elif trait_type == "background":
            # Backgrounds typically cannot be purchased with XP
            return 0
        elif trait_type == "virtue":
            return current_rating * costs["virtue"]
        elif trait_type == "humanity":
            return current_rating * costs["humanity"]
        elif trait_type == "willpower":
            return current_rating * costs["willpower"]
        
        return 0
    
    def snapshot_creation_values(self):
        """Snapshot current trait values as creation values when leaving creation mode."""
        self.creation_attributes = self.attributes.copy()
        self.creation_abilities = self.abilities.copy()
        self.creation_disciplines = self.disciplines.copy()
        self.creation_backgrounds = self.backgrounds.copy()
        self.creation_conscience = self.conscience
        self.creation_self_control = self.self_control
        self.creation_courage = self.courage
    
    def get_creation_value(self, trait_type: str, trait_name: str) -> int:
        """Get the creation mode value for a trait."""
        if trait_type == "attribute":
            return self.creation_attributes.get(trait_name, 1)
        elif trait_type == "ability":
            return self.creation_abilities.get(trait_name, 0)
        elif trait_type == "discipline":
            return self.creation_disciplines.get(trait_name, 0)
        elif trait_type == "background":
            return self.creation_backgrounds.get(trait_name, 0)
        elif trait_type == "virtue":
            if trait_name == "Conscience":
                return self.creation_conscience
            elif trait_name == "Self-Control":
                return self.creation_self_control
            elif trait_name == "Courage":
                return self.creation_courage
        return 0
    
    def calculate_freebie_cost(self, trait_type: str, trait_name: str, 
                                old_value: int, new_value: int) -> int:
        """Calculate freebie point cost for changing a trait."""
        if new_value <= old_value:
            return 0  # No cost for decreasing or staying the same
        
        creation_value = self.get_creation_value(trait_type, trait_name)
        old_above_creation = max(0, old_value - creation_value)
        new_above_creation = max(0, new_value - creation_value)
        dots_purchased = new_above_creation - old_above_creation
        
        if dots_purchased <= 0:
            return 0
        
        costs = FREEBIE_COSTS
        if trait_type == "attribute":
            return dots_purchased * costs["attribute"]
        elif trait_type == "ability":
            return dots_purchased * costs["ability"]
        elif trait_type == "discipline":
            return dots_purchased * costs["discipline"]
        elif trait_type == "background":
            return dots_purchased * costs["background"]
        elif trait_type == "virtue":
            return dots_purchased * costs["virtue"]
        
        return 0
    
    def calculate_xp_cost_for_change(self, trait_type: str, trait_name: str,
                                     old_value: int, new_value: int) -> int:
        """Calculate total XP cost for changing a trait."""
        if new_value <= old_value:
            return 0  # No cost for decreasing or staying the same
        
        total_cost = 0
        for rating in range(old_value, new_value):
            total_cost += self.calculate_xp_cost_for_increase(trait_type, trait_name, rating)
        
        return total_cost
    
    def can_decrease_trait(self, trait_type: str, trait_name: str, current_value: int) -> bool:
        """Check if a trait can be decreased (only if purchased with freebie points and still in freebie mode)."""
        if self.creation_mode == "creation":
            return True  # Can decrease in creation mode
        
        creation_value = self.get_creation_value(trait_type, trait_name)
        
        # Can't decrease below creation value
        if current_value <= creation_value:
            return False
        
        # Can only decrease if in freebie mode and was purchased with freebie points
        if self.creation_mode == "freebie":
            # Check if this trait has freebie purchases
            key = f"{trait_type}:{trait_name}"
            freebie_dots = self.freebie_purchases.get(key, 0)
            dots_above_creation = current_value - creation_value
            # Can decrease if there are freebie purchases and we're only removing freebie-purchased dots
            return freebie_dots > 0 and dots_above_creation <= freebie_dots
        
        # In XP mode, cannot decrease (even freebie purchases are locked once you leave freebie mode)
        return False
    
    def record_freebie_purchase(self, trait_type: str, trait_name: str, dots: int):
        """Record that dots were purchased with freebie points."""
        key = f"{trait_type}:{trait_name}"
        self.freebie_purchases[key] = self.freebie_purchases.get(key, 0) + dots
    
    def remove_freebie_purchase(self, trait_type: str, trait_name: str, dots: int):
        """Remove freebie purchase record when dots are removed."""
        key = f"{trait_type}:{trait_name}"
        current = self.freebie_purchases.get(key, 0)
        self.freebie_purchases[key] = max(0, current - dots)
        if self.freebie_purchases[key] == 0:
            del self.freebie_purchases[key]
    
    def set_clan(self, clan_name: str):
        """Set the character's clan/bloodline and update related traits."""
        self.clan = clan_name
        
        if clan_name in CLANS:
            clan_data = CLANS[clan_name]
            self.clan_weakness = clan_data.get("weakness", "")
            
            # Handle Nosferatu Appearance
            if clan_name == "Nosferatu":
                self.attributes["Appearance"] = 0
            
            # Set default sect
            self.sect = clan_data.get("sect", "")
        elif clan_name in BLOODLINES:
            bloodline_data = BLOODLINES[clan_name]
            self.clan_weakness = bloodline_data.get("weakness", "")
            
            # Handle Appearance 0 bloodlines
            if clan_name in ["Gargoyles", "Harbingers of Skulls", "Samedi"]:
                self.attributes["Appearance"] = 0
            
            # Set default sect
            self.sect = bloodline_data.get("sect", "")
    
    def to_dict(self) -> dict:
        """Convert character to dictionary for serialization."""
        return {
            "name": self.name,
            "player": self.player,
            "chronicle": self.chronicle,
            "concept": self.concept,
            "clan": self.clan,
            "generation": self.generation,
            "sire": self.sire,
            "sect": self.sect,
            "nature": self.nature,
            "demeanor": self.demeanor,
            "attributes": self.attributes,
            "attribute_priorities": self.attribute_priorities,
            "ability_priorities": self.ability_priorities,
            "abilities": self.abilities,
            "specialties": self.specialties,
            "disciplines": self.disciplines,
            "blood_magic_paths": self.blood_magic_paths,
            "backgrounds": self.backgrounds,
            "conscience": self.conscience,
            "self_control": self.self_control,
            "courage": self.courage,
            "uses_path_virtues": self.uses_path_virtues,
            "humanity": self.humanity,
            "path_name": self.path_name,
            "willpower": self.willpower,
            "willpower_current": self.willpower_current,
            "blood_pool": self.blood_pool,
            "blood_pool_max": self.blood_pool_max,
            "health_levels": self.health_levels,
            "clan_weakness": self.clan_weakness,
            "feeding_restriction": self.feeding_restriction,
            "derangements": self.derangements,
            "derangement": self.derangement,
            "rituals": self.rituals,
            "merits": self.merits,
            "flaws": self.flaws,
            "experience_total": self.experience_total,
            "experience_spent": self.experience_spent,
            "experience_log": self.experience_log,
            "creation_mode": self.creation_mode,
            "freebie_points_spent": self.freebie_points_spent,
            "creation_attributes": self.creation_attributes,
            "creation_abilities": self.creation_abilities,
            "creation_disciplines": self.creation_disciplines,
            "creation_backgrounds": self.creation_backgrounds,
            "creation_conscience": self.creation_conscience,
            "creation_self_control": self.creation_self_control,
            "creation_courage": self.creation_courage,
            "freebie_purchases": self.freebie_purchases,
            "created_date": self.created_date,
            "modified_date": self.modified_date,
            "notes": self.notes,
            "description": self.description,
            "haven": self.haven,
            "allow_physical_disciplines_to_all": self.allow_physical_disciplines_to_all,
            "uncapped_merits_flaws": self.uncapped_merits_flaws,
            "dark_ages_mode": self.dark_ages_mode,
            "gm_dot_forcing_mode": self.gm_dot_forcing_mode
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Character':
        """Create character from dictionary."""
        char = cls()
        for key, value in data.items():
            if hasattr(char, key):
                setattr(char, key, value)
        return char
    
    def save_to_markdown(self, filepath: str):
        """Save character to markdown file."""
        self.modified_date = datetime.now().isoformat()
        
        md_content = self._generate_markdown()
        
        # Append JSON data as a hidden block
        json_data = json.dumps(self.to_dict(), indent=2)
        md_content += f"\n\n<!-- CHARACTER_DATA\n{json_data}\nEND_CHARACTER_DATA -->\n"
        
        with open(filepath, 'w') as f:
            f.write(md_content)
    
    def _generate_markdown(self) -> str:
        """Generate readable markdown representation."""
        lines = []
        lines.append(f"# {self.name}")
        lines.append("")
        
        # Identity
        lines.append("## Identity")
        lines.append(f"- **Player:** {self.player}")
        lines.append(f"- **Chronicle:** {self.chronicle}")
        lines.append(f"- **Concept:** {self.concept}")
        lines.append(f"- **Clan:** {self.clan}")
        lines.append(f"- **Generation:** {self.effective_generation}th")
        lines.append(f"- **Sire:** {self.sire}")
        lines.append(f"- **Sect:** {self.sect}")
        lines.append(f"- **Nature:** {self.nature}")
        lines.append(f"- **Demeanor:** {self.demeanor}")
        lines.append("")
        
        # Attributes
        lines.append("## Attributes")
        for category, attrs in ATTRIBUTES.items():
            lines.append(f"### {category}")
            for attr in attrs:
                rating = self.attributes.get(attr, 1)
                max_dots = 5
                dots = "●" * rating + "○" * (max_dots - rating)
                spec = ""
                if attr in self.specialties:
                    spec = f" ({', '.join(self.specialties[attr])})"
                lines.append(f"- **{attr}:** {dots}{spec}")
            lines.append("")
        
        # Abilities
        lines.append("## Abilities")
        for category in ["Talents", "Skills", "Knowledges"]:
            lines.append(f"### {category}")
            abilities_in_cat = [a for a in self.abilities.keys()
                              if self.get_ability_category(a) == category]
            for ability in sorted(abilities_in_cat):
                rating = self.abilities[ability]
                if rating > 0:
                    dots = "●" * rating + "○" * (5 - rating)
                    spec = ""
                    if ability in self.specialties:
                        spec = f" ({', '.join(self.specialties[ability])})"
                    lines.append(f"- **{ability}:** {dots}{spec}")
            lines.append("")
        
        # Disciplines
        lines.append("## Disciplines")
        clan_discs = self.get_clan_disciplines()
        for disc, rating in sorted(self.disciplines.items()):
            if rating > 0:
                dots = "●" * rating + "○" * (5 - rating)
                clan_marker = " (Clan)" if disc in clan_discs else ""
                lines.append(f"- **{disc}:** {dots}{clan_marker}")
        lines.append("")
        
        # Backgrounds
        lines.append("## Backgrounds")
        for bg, rating in sorted(self.backgrounds.items()):
            if rating > 0:
                dots = "●" * rating + "○" * (5 - rating)
                lines.append(f"- **{bg}:** {dots}")
        lines.append("")
        
        # Virtues
        lines.append("## Virtues")
        virtue_names = ["Conviction", "Instinct"] if self.uses_path_virtues else ["Conscience", "Self-Control"]
        lines.append(f"- **{virtue_names[0]}:** " + "●" * self.conscience + "○" * (5 - self.conscience))
        lines.append(f"- **{virtue_names[1]}:** " + "●" * self.self_control + "○" * (5 - self.self_control))
        lines.append(f"- **Courage:** " + "●" * self.courage + "○" * (5 - self.courage))
        lines.append("")
        
        # Core Traits
        lines.append("## Core Traits")
        path_label = self.path_name if self.path_name != "Humanity" else "Humanity"
        humanity_dots = "●" * self.humanity + "○" * (10 - self.humanity)
        lines.append(f"- **{path_label}:** {humanity_dots}")
        will_dots = "●" * self.willpower + "○" * (10 - self.willpower)
        lines.append(f"- **Willpower:** {will_dots} (Current: {self.willpower_current})")
        lines.append(f"- **Blood Pool:** {self.blood_pool}/{self.blood_pool_max}")
        lines.append(f"- **Blood per Turn:** {self.blood_per_turn}")
        lines.append("")
        
        # Clan Weakness
        if self.clan_weakness:
            lines.append("## Clan Weakness")
            lines.append(self.clan_weakness)
            lines.append("")
        
        # Derangements
        all_derangements = self.derangements if self.derangements else ([self.derangement] if self.derangement else [])
        if all_derangements:
            lines.append("## Derangements")
            for d in all_derangements:
                lines.append(f"- {d}")
            lines.append("")
        
        # Rituals
        if self.rituals:
            lines.append("## Rituals")
            for r in self.rituals:
                lines.append(f"- {r}")
            lines.append("")
        
        # Feeding Restriction
        if self.feeding_restriction:
            lines.append("## Feeding Restriction")
            lines.append(self.feeding_restriction)
            lines.append("")
        
        # Merits and Flaws
        if self.merits or self.flaws:
            lines.append("## Merits and Flaws")
            if self.merits:
                lines.append("### Merits")
                for merit, cost in sorted(self.merits.items()):
                    lines.append(f"- {merit} ({cost} pts)")
            if self.flaws:
                lines.append("### Flaws")
                for flaw, bonus in sorted(self.flaws.items()):
                    lines.append(f"- {flaw} ({bonus} pts)")
            lines.append("")
        
        # Experience
        lines.append("## Experience")
        lines.append(f"- **Total:** {self.experience_total}")
        lines.append(f"- **Spent:** {self.experience_spent}")
        lines.append(f"- **Available:** {self.experience_available}")
        lines.append("")
        
        # Haven
        if self.haven:
            lines.append("## Haven")
            lines.append(self.haven)
            lines.append("")
        
        # Description
        if self.description:
            lines.append("## Description")
            lines.append(self.description)
            lines.append("")
        
        # Notes
        if self.notes:
            lines.append("## Notes")
            lines.append(self.notes)
            lines.append("")
        
        return "\n".join(lines)
    
    @classmethod
    def load_from_markdown(cls, filepath: str) -> 'Character':
        """Load character from markdown file."""
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Extract JSON data from hidden block
        import re
        match = re.search(r'<!-- CHARACTER_DATA\n(.*?)\nEND_CHARACTER_DATA -->',
                         content, re.DOTALL)
        
        if match:
            json_data = json.loads(match.group(1))
            return cls.from_dict(json_data)
        
        # Fallback: create new character with just the name from title
        char = cls()
        title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
        if title_match:
            char.name = title_match.group(1)
        return char
    
    def export_to_text(self, filepath: str):
        """Export character to plain text file."""
        lines = []
        lines.append("=" * 68)
        lines.append(f"  {self.name.upper()}")
        lines.append("  Vampire: The Masquerade 20th Anniversary Edition")
        lines.append("=" * 68)
        lines.append("")
        
        # Identity
        lines.append("-" * 30 + " IDENTITY " + "-" * 28)
        lines.append(f"Player: {self.player:<30} Chronicle: {self.chronicle}")
        lines.append(f"Concept: {self.concept:<28} Clan: {self.clan}")
        lines.append(f"Generation: {self.effective_generation}th{' ' * 24} Sire: {self.sire}")
        lines.append(f"Nature: {self.nature:<29} Demeanor: {self.demeanor}")
        lines.append(f"Sect: {self.sect}")
        lines.append("")
        
        # Attributes
        lines.append("-" * 28 + " ATTRIBUTES " + "-" * 28)
        
        # Format attributes in columns
        phys = ATTRIBUTES["Physical"]
        soc = ATTRIBUTES["Social"]
        ment = ATTRIBUTES["Mental"]
        
        lines.append(f"{'PHYSICAL':<22} {'SOCIAL':<22} {'MENTAL':<22}")
        for i in range(3):
            p_attr = phys[i]
            s_attr = soc[i]
            m_attr = ment[i]
            p_dots = "●" * self.attributes.get(p_attr, 1) + "○" * (5 - self.attributes.get(p_attr, 1))
            s_dots = "●" * self.attributes.get(s_attr, 1) + "○" * (5 - self.attributes.get(s_attr, 1))
            m_dots = "●" * self.attributes.get(m_attr, 1) + "○" * (5 - self.attributes.get(m_attr, 1))
            lines.append(f"{p_attr:<12} {p_dots}  {s_attr:<12} {s_dots}  {m_attr:<12} {m_dots}")
        lines.append("")
        
        # Abilities
        lines.append("-" * 28 + " ABILITIES " + "-" * 29)
        lines.append(f"{'TALENTS':<22} {'SKILLS':<22} {'KNOWLEDGES':<22}")
        
        talents = [a for a in self.abilities if self.get_ability_category(a) == "Talents"]
        skills = [a for a in self.abilities if self.get_ability_category(a) == "Skills"]
        knowledges = [a for a in self.abilities if self.get_ability_category(a) == "Knowledges"]
        
        max_len = max(len(talents), len(skills), len(knowledges), 1)
        for i in range(max_len):
            t = talents[i] if i < len(talents) else ""
            s = skills[i] if i < len(skills) else ""
            k = knowledges[i] if i < len(knowledges) else ""
            
            t_dots = "●" * self.abilities.get(t, 0) + "○" * (5 - self.abilities.get(t, 0)) if t else "     "
            s_dots = "●" * self.abilities.get(s, 0) + "○" * (5 - self.abilities.get(s, 0)) if s else "     "
            k_dots = "●" * self.abilities.get(k, 0) + "○" * (5 - self.abilities.get(k, 0)) if k else "     "
            
            lines.append(f"{t:<12} {t_dots}  {s:<12} {s_dots}  {k:<12} {k_dots}")
        lines.append("")
        
        # Disciplines
        lines.append("-" * 28 + " DISCIPLINES " + "-" * 27)
        disc_strs = []
        for disc, rating in sorted(self.disciplines.items()):
            if rating > 0:
                dots = "●" * rating + "○" * (5 - rating)
                disc_strs.append(f"{disc:<15} {dots}")
        
        for i in range(0, len(disc_strs), 3):
            row = disc_strs[i:i+3]
            lines.append("  ".join(row))
        lines.append("")
        
        # Backgrounds
        lines.append("-" * 27 + " BACKGROUNDS " + "-" * 28)
        bg_strs = []
        for bg, rating in sorted(self.backgrounds.items()):
            if rating > 0:
                dots = "●" * rating + "○" * (5 - rating)
                bg_strs.append(f"{bg:<15} {dots}")
        
        for i in range(0, len(bg_strs), 3):
            row = bg_strs[i:i+3]
            lines.append("  ".join(row))
        lines.append("")
        
        # Virtues
        lines.append("-" * 29 + " VIRTUES " + "-" * 30)
        virtue_names = ["Conviction", "Instinct"] if self.uses_path_virtues else ["Conscience", "Self-Control"]
        lines.append(f"{virtue_names[0]:<15} " + "●" * self.conscience + "○" * (5 - self.conscience))
        lines.append(f"{virtue_names[1]:<15} " + "●" * self.self_control + "○" * (5 - self.self_control))
        lines.append(f"{'Courage':<15} " + "●" * self.courage + "○" * (5 - self.courage))
        lines.append("")
        
        # Core Traits
        lines.append("-" * 27 + " CORE TRAITS " + "-" * 28)
        path_label = self.path_name if self.path_name != "Humanity" else "Humanity"
        humanity_dots = "●" * self.humanity + "○" * (10 - self.humanity)
        will_dots = "●" * self.willpower + "○" * (10 - self.willpower)
        lines.append(f"{path_label}:    {humanity_dots}")
        lines.append(f"Willpower:   {will_dots}  (Current: {self.willpower_current})")
        lines.append(f"Blood Pool:  {self.blood_pool}/{self.blood_pool_max}  (Per Turn: {self.blood_per_turn})")
        lines.append("")
        
        # Health
        lines.append("-" * 30 + " HEALTH " + "-" * 30)
        health_labels = ["Bruised -0", "Hurt -1", "Injured -1", "Wounded -2",
                        "Mauled -2", "Crippled -5", "Incapacitated"]
        for label in health_labels:
            key = label.split()[0]
            marked = "[X]" if self.health_levels.get(key, False) else "[ ]"
            lines.append(f"  {marked} {label}")
        lines.append("")
        
        # Clan Weakness
        if self.clan_weakness:
            lines.append("-" * 26 + " CLAN WEAKNESS " + "-" * 27)
            lines.append(self.clan_weakness)
            lines.append("")
        
        # Derangements
        all_derangements = self.derangements if self.derangements else ([self.derangement] if self.derangement else [])
        if all_derangements:
            lines.append("-" * 26 + " DERANGEMENTS " + "-" * 27)
            for d in all_derangements:
                lines.append(f"  {d}")
            lines.append("")
        
        # Rituals
        if self.rituals:
            lines.append("-" * 26 + " RITUALS " + "-" * 30)
            for r in self.rituals:
                lines.append(f"  {r}")
            lines.append("")
        
        # Merits and Flaws
        if self.merits or self.flaws:
            lines.append("-" * 26 + " MERITS & FLAWS " + "-" * 26)
            if self.merits:
                lines.append("MERITS:")
                for merit, cost in sorted(self.merits.items()):
                    lines.append(f"  {merit} ({cost} pts)")
            if self.flaws:
                lines.append("FLAWS:")
                for flaw, bonus in sorted(self.flaws.items()):
                    lines.append(f"  {flaw} ({bonus} pts)")
            lines.append("")
        
        # Experience
        lines.append("-" * 28 + " EXPERIENCE " + "-" * 28)
        lines.append(f"Total: {self.experience_total}  Spent: {self.experience_spent}  Available: {self.experience_available}")
        lines.append("")
        
        # Notes
        if self.notes:
            lines.append("-" * 30 + " NOTES " + "-" * 31)
            lines.append(self.notes)
            lines.append("")
        
        lines.append("=" * 68)
        lines.append(f"Created: {self.created_date}  Modified: {self.modified_date}")
        lines.append("=" * 68)
        
        with open(filepath, 'w') as f:
            f.write("\n".join(lines))

