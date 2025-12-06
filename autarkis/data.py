"""
Vampire: The Masquerade 20th Anniversary Edition Character Data
Contains all game data for attributes, abilities, backgrounds, disciplines, clans, merits, flaws, etc.
"""

# ============================================================================
# ATTRIBUTES
# ============================================================================

ATTRIBUTES = {
    "Physical": ["Strength", "Dexterity", "Stamina"],
    "Social": ["Charisma", "Manipulation", "Appearance"],
    "Mental": ["Perception", "Intelligence", "Wits"]
}

# ============================================================================
# ABILITIES
# ============================================================================

TALENTS = [
    "Alertness", "Athletics", "Awareness", "Brawl", "Empathy",
    "Expression", "Intimidation", "Leadership", "Streetwise", "Subterfuge"
]

SKILLS = [
    "Animal Ken", "Crafts", "Drive", "Etiquette", "Firearms",
    "Larceny", "Melee", "Performance", "Stealth", "Survival"
]

KNOWLEDGES = [
    "Academics", "Computer", "Finance", "Investigation", "Law",
    "Medicine", "Occult", "Politics", "Science", "Technology"
]

ABILITIES = {
    "Talents": TALENTS,
    "Skills": SKILLS,
    "Knowledges": KNOWLEDGES
}

# ============================================================================
# DISCIPLINES
# ============================================================================

DISCIPLINES = [
    "Animalism", "Auspex", "Celerity", "Chimerstry", "Dementation",
    "Dominate", "Fortitude", "Necromancy", "Obfuscate", "Obtenebration",
    "Potence", "Presence", "Protean", "Quietus", "Serpentis",
    "Thaumaturgy", "Vicissitude"
]

# Thaumaturgy and Necromancy paths for those disciplines
THAUMATURGY_PATHS = [
    "Path of Blood", "Path of Conjuring", "Path of Corruption",
    "Path of Mars", "Path of Technomancy", "Path of the Father's Vengeance",
    "Green Path", "Hands of Destruction", "Lure of Flames",
    "Movement of the Mind", "Neptune's Might", "Weather Control"
]

NECROMANCY_PATHS = [
    "Sepulchre Path", "Bone Path", "Ash Path",
    "Cenotaph Path", "Corpse in the Monster", "Grave's Decay",
    "Mortuus Path", "Path of the Four Humors", "Vitreous Path"
]

# ============================================================================
# CLANS
# ============================================================================

CLANS = {
    "Assamite": {
        "nickname": "Assassins",
        "sect": "Independent",
        "disciplines": ["Celerity", "Obfuscate", "Quietus"],
        "weakness": "Blood Curse: Consuming Kindred blood causes lethal damage (1 level per blood point). Diablerie causes aggravated damage.",
        "description": "Hired killers and assassins who operate outside the Sects"
    },
    "Brujah": {
        "nickname": "Rabble",
        "sect": "Camarilla",
        "disciplines": ["Celerity", "Potence", "Presence"],
        "weakness": "Frenzy difficulties are +2. Cannot spend Willpower to avoid frenzy.",
        "description": "Passionate rebels and agitators who were once philosopher-kings"
    },
    "Followers of Set": {
        "nickname": "Setites, Serpents",
        "sect": "Independent",
        "disciplines": ["Obfuscate", "Presence", "Serpentis"],
        "weakness": "Light sensitivity: +2 damage from sunlight, -1 die in bright light",
        "description": "Tempters and corruptors who worship the dark god Set"
    },
    "Gangrel": {
        "nickname": "Outlanders",
        "sect": "Camarilla",
        "disciplines": ["Animalism", "Fortitude", "Protean"],
        "weakness": "Each frenzy leaves a permanent animal feature",
        "description": "Bestial wanderers with a deep connection to their inner Beast"
    },
    "Giovanni": {
        "nickname": "Necromancers",
        "sect": "Independent",
        "disciplines": ["Dominate", "Necromancy", "Potence"],
        "weakness": "Kiss causes double damage to mortals",
        "description": "Wealthy necromancers who deal in death and commerce"
    },
    "Lasombra": {
        "nickname": "Keepers",
        "sect": "Sabbat",
        "disciplines": ["Dominate", "Obtenebration", "Potence"],
        "weakness": "Cast no reflection in mirrors or other surfaces",
        "description": "Shadow-wielding lords of the Sabbat"
    },
    "Malkavian": {
        "nickname": "Lunatics",
        "sect": "Camarilla",
        "disciplines": ["Auspex", "Dementation", "Obfuscate"],
        "weakness": "Permanent, incurable derangement",
        "description": "Mad seers whose insights come at the cost of sanity"
    },
    "Nosferatu": {
        "nickname": "Sewer Rats",
        "sect": "Camarilla",
        "disciplines": ["Animalism", "Obfuscate", "Potence"],
        "weakness": "Appearance 0, may never improve it",
        "description": "Hideously disfigured information brokers of the undead"
    },
    "Ravnos": {
        "nickname": "Deceivers",
        "sect": "Independent",
        "disciplines": ["Animalism", "Chimerstry", "Fortitude"],
        "weakness": "Must indulge a specific vice or roll Self-Control/Instinct (diff 6)",
        "description": "Illusionists and tricksters driven by their vices"
    },
    "Toreador": {
        "nickname": "Degenerates",
        "sect": "Camarilla",
        "disciplines": ["Auspex", "Celerity", "Presence"],
        "weakness": "Entranced by beauty; must roll Self-Control/Instinct (diff 6) or be captivated",
        "description": "Artists and aesthetes obsessed with beauty and sensation"
    },
    "Tremere": {
        "nickname": "Warlocks",
        "sect": "Camarilla",
        "disciplines": ["Auspex", "Dominate", "Thaumaturgy"],
        "weakness": "Blood bond after only two drinks instead of three",
        "description": "Blood sorcerers organized in a rigid magical hierarchy"
    },
    "Tzimisce": {
        "nickname": "Fiends",
        "sect": "Sabbat",
        "disciplines": ["Animalism", "Auspex", "Vicissitude"],
        "weakness": "Must rest with native soil; -1 die pool per night without it (cumulative)",
        "description": "Flesh-crafting lords of Eastern Europe"
    },
    "Ventrue": {
        "nickname": "Blue Bloods",
        "sect": "Camarilla",
        "disciplines": ["Dominate", "Fortitude", "Presence"],
        "weakness": "Can only feed from a specific type of mortal",
        "description": "Aristocratic rulers who claim leadership of the Camarilla"
    },
    "Caitiff": {
        "nickname": "Clanless",
        "sect": "None",
        "disciplines": [],  # Can choose any
        "weakness": "No Clan support, all Discipline costs at x6",
        "description": "Clanless outcasts with thin or unknown blood"
    }
}

# ============================================================================
# SECTS
# ============================================================================

SECTS = {
    "Camarilla": {
        "description": "The Ivory Tower - upholds the Masquerade and Kindred society",
        "clans": ["Brujah", "Gangrel", "Malkavian", "Nosferatu", "Toreador", "Tremere", "Ventrue"]
    },
    "Sabbat": {
        "description": "The Sword of Caine - rejects humanity, prepares for Gehenna",
        "clans": ["Lasombra", "Tzimisce"]
    },
    "Anarchs": {
        "description": "The Anarch Movement - seeks freedom from elder tyranny",
        "clans": []  # Can include any clan
    },
    "Independent": {
        "description": "Independent Clans - remain outside the Sect wars",
        "clans": ["Assamite", "Followers of Set", "Giovanni", "Ravnos"]
    },
    "Autarkis": {
        "description": "Unaffiliated - vampires who reject all Sect membership",
        "clans": []
    }
}

# ============================================================================
# BACKGROUNDS
# ============================================================================

BACKGROUNDS = [
    ("Allies", "Mortal friends who help you"),
    ("Alternate Identity", "A false identity with documentation"),
    ("Contacts", "Information sources in various fields"),
    ("Domain", "Territory acknowledged as yours"),
    ("Fame", "Recognition in mortal society"),
    ("Generation", "Closeness to Caine (lowers Generation)"),
    ("Herd", "Regular, reliable feeding sources"),
    ("Influence", "Political power in mortal society"),
    ("Mentor", "An elder who guides and teaches you"),
    ("Resources", "Wealth and material assets"),
    ("Retainers", "Servants, ghouls, or loyal followers"),
    ("Status", "Standing in Kindred society")
]

# ============================================================================
# VIRTUES
# ============================================================================

VIRTUES_HUMANITY = {
    "Conscience": "Sense of right and wrong",
    "Self-Control": "Ability to maintain composure and resist the Beast",
    "Courage": "Ability to face fear and danger"
}

VIRTUES_PATH = {
    "Conviction": "Certainty in one's beliefs (replaces Conscience)",
    "Instinct": "Ability to act on primal impulses (replaces Self-Control)",
    "Courage": "Ability to face fear and danger"
}

# ============================================================================
# ARCHETYPES (Nature & Demeanor)
# ============================================================================

ARCHETYPES = {
    "Architect": "You create something of lasting value",
    "Autocrat": "You want to be in charge",
    "Bon Vivant": "Unlife is meant to be enjoyed",
    "Bravo": "Might makes right",
    "Capitalist": "Everything has a price",
    "Caregiver": "You protect and nurture others",
    "Celebrant": "You pursue your passion above all",
    "Chameleon": "You adapt to blend in anywhere",
    "Child": "You need others to look after you",
    "Competitor": "Every interaction is a contest to win",
    "Conformist": "You follow the strongest leader",
    "Conniver": "Others exist to serve your needs",
    "Creep Show": "You revel in shocking others",
    "Curmudgeon": "Everything is flawed and disappointing",
    "Dabbler": "You flit from interest to interest",
    "Deviant": "You reject mainstream values",
    "Director": "You bring order to chaos",
    "Enigma": "Your motives are unfathomable",
    "Eye of the Storm": "Chaos follows wherever you go",
    "Fanatic": "Your cause consumes you",
    "Gallant": "You live for attention and adoration",
    "Guru": "You guide others to enlightenment",
    "Idealist": "You believe in a higher purpose",
    "Judge": "You seek justice and truth",
    "Loner": "You prefer your own company",
    "Martyr": "You suffer for your cause",
    "Masochist": "You test your limits through pain",
    "Monster": "You embrace your dark nature",
    "Pedagogue": "You teach and inform others",
    "Penitent": "You atone for your sins",
    "Perfectionist": "Nothing less than flawless will do",
    "Rebel": "You challenge authority",
    "Rogue": "You look out for yourself first",
    "Sadist": "You enjoy inflicting pain",
    "Scientist": "You seek to understand through logic",
    "Sociopath": "The weak deserve to be culled",
    "Soldier": "You follow orders with your own methods",
    "Survivor": "You endure no matter what",
    "Thrill-Seeker": "You live for danger",
    "Traditionalist": "The old ways are best",
    "Trickster": "You find humor in everything",
    "Visionary": "You see beyond the mundane"
}

# ============================================================================
# DERANGEMENTS
# ============================================================================

DERANGEMENTS = [
    "Amnesia", "Anxiety", "Bulimia", "Compulsion", "Crimson Rage",
    "Delusions of Grandeur", "Desensitization", "Dissociation",
    "Fugue", "Hysteria", "Immortal Terror", "Intellectualization",
    "Manic-Depression", "Megalomania", "Memory Lapses", "Multiple Personalities",
    "Obsession", "Obsessive/Compulsive", "Overcompensation", "Paranoia",
    "Perfection", "Phantasmagoria", "Power-Object Fixation", "Regression",
    "Sanguinary Animism", "Schizophrenia", "Self-Annihilation Impulse",
    "Sexual Dysfunction", "Synesthesia", "Visions"
]

# ============================================================================
# MERITS AND FLAWS
# ============================================================================

MERITS = {
    "Physical": {
        "Acute Sense": {"cost": 1, "description": "One sense is exceptionally sharp (-2 difficulty)"},
        "Ambidextrous": {"cost": 1, "description": "No off-hand penalty"},
        "Bruiser": {"cost": 1, "description": "-1 difficulty on Intimidation rolls"},
        "Catlike Balance": {"cost": 1, "description": "-2 difficulty on balance rolls"},
        "Early Riser": {"cost": 1, "description": "Humanity/Path treated as 10 for rising time"},
        "Eat Food": {"cost": 1, "description": "Can eat food (must expel later)"},
        "Friendly Face": {"cost": 1, "description": "-1 difficulty on Social rolls with strangers"},
        "Blush of Health": {"cost": 2, "description": "Appear more alive than other vampires"},
        "Enchanting Voice": {"cost": 2, "description": "-2 difficulty on voice-based rolls"},
        "Daredevil": {"cost": 3, "description": "+3 dice on risky non-combat actions"},
        "Efficient Digestion": {"cost": 3, "description": "Gain extra blood point per 2 consumed"},
        "Huge Size": {"cost": 4, "description": "Extra Bruised health level"}
    },
    "Mental": {
        "Coldly Logical": {"cost": 1, "description": "-1 difficulty to see through emotional manipulation"},
        "Common Sense": {"cost": 1, "description": "Storyteller warns you before foolish actions"},
        "Concentration": {"cost": 1, "description": "Ignore penalties from distractions"},
        "Introspection": {"cost": 1, "description": "+2 dice vs. characters with same Nature/Demeanor"},
        "Language": {"cost": 1, "description": "Know an additional language"},
        "Time Sense": {"cost": 1, "description": "Always know what time it is"},
        "Useful Knowledge": {"cost": 1, "description": "Expertise that interests an elder"},
        "Code of Honor": {"cost": 2, "description": "+2 dice on Willpower/Virtue when following code"},
        "Computer Aptitude": {"cost": 2, "description": "-2 difficulty on computer rolls"},
        "Eidetic Memory": {"cost": 2, "description": "Perfect recall"},
        "Light Sleeper": {"cost": 2, "description": "Wake instantly, ignore day rules"},
        "Natural Linguist": {"cost": 2, "description": "+3 dice on language rolls, 2 languages per Merit"},
        "Calm Heart": {"cost": 3, "description": "+2 dice to resist frenzy (not Brujah)"},
        "Iron Will": {"cost": 3, "description": "+3 difficulty to mind-affecting powers"},
        "Precocious": {"cost": 3, "description": "Learn Abilities faster, half XP cost"}
    },
    "Social": {
        "Prestigious Sire": {"cost": 1, "description": "Your sire has status; +1 die on Social rolls"},
        "Natural Leader": {"cost": 1, "description": "-2 difficulty on Leadership rolls"},
        "Debt of Gratitude": {"cost": 1, "description": "An elder owes you a favor"},
        "Favor": {"cost": 1, "description": "Someone important owes you"},
        "Old Pal": {"cost": 2, "description": "Close friend who's always willing to help"},
        "Sanctity": {"cost": 2, "description": "Others sense your purity; +2 dice on Social"},
        "Clan Friendship": {"cost": 3, "description": "Friendly with another Clan"},
        "Mole": {"cost": 3, "description": "Informant in an enemy organization"},
        "Rep": {"cost": 3, "description": "Good reputation, +3 dice on Social with those who know"},
        "Lawman's Friend": {"cost": 3, "description": "Contacts in law enforcement"}
    },
    "Supernatural": {
        "Medium": {"cost": 2, "description": "Can see and communicate with ghosts"},
        "Magic Resistance": {"cost": 2, "description": "+2 dice to resist magic (not Disciplines)"},
        "Oracular Ability": {"cost": 3, "description": "Receive visions of the future"},
        "Spirit Mentor": {"cost": 3, "description": "A spirit guide advises you"},
        "Hidden Diablerie": {"cost": 3, "description": "Aura doesn't show diablerie"},
        "Lucky": {"cost": 3, "description": "Reroll three failed dice once per story"},
        "True Love": {"cost": 4, "description": "True love grants +1 Willpower per story"},
        "Nine Lives": {"cost": 6, "description": "Escape Final Death nine times"},
        "Additional Discipline": {"cost": 5, "description": "Extra Clan Discipline (not Caitiff)"},
        "Unbondable": {"cost": 5, "description": "Immune to blood bonds (not Tremere)"}
    }
}

FLAWS = {
    "Physical": {
        "Hard of Hearing": {"bonus": 1, "description": "+2 difficulty on hearing rolls"},
        "Short": {"bonus": 1, "description": "4.5 feet or less; movement penalties"},
        "Smell of the Grave": {"bonus": 1, "description": "+1 difficulty on Social with mortals"},
        "Tic/Twitch": {"bonus": 1, "description": "Nervous habit reveals stress"},
        "Bad Sight": {"bonus": 1, "description": "+2 difficulty on sight rolls (correctable)"},
        "Fourteenth Generation": {"bonus": 2, "description": "Only 8 usable blood points; max Discipline 4"},
        "Disfigured": {"bonus": 2, "description": "+2 difficulty on Social; max Appearance 2"},
        "Dulled Bite": {"bonus": 2, "description": "Fangs don't retract fully"},
        "Infectious Bite": {"bonus": 2, "description": "Bite may cause illness"},
        "One Eye": {"bonus": 2, "description": "+2 difficulty on sight/depth perception"},
        "Vulnerability to Silver": {"bonus": 2, "description": "Silver causes aggravated damage"},
        "Open Wound": {"bonus": 2, "description": "Wound costs extra blood; +1 Social difficulty"},
        "Addiction": {"bonus": 3, "description": "Must feed on addicted blood or frenzy"},
        "Child": {"bonus": 3, "description": "Embraced as child; max Strength/Stamina 2"},
        "Deformity": {"bonus": 3, "description": "Misshapen limb; Dex -2, Social +1 diff"},
        "Glowing Eyes": {"bonus": 3, "description": "Eyes glow; +1 diff sight, +2 diff Stealth"},
        "Lame": {"bonus": 3, "description": "Cannot run; 1/4 walking speed"},
        "Monstrous": {"bonus": 3, "description": "Appearance 0 (not Nosferatu)"},
        "Permanent Fangs": {"bonus": 3, "description": "Fangs always visible; max Appearance 3"},
        "Permanent Wound": {"bonus": 3, "description": "Rise each night at Wounded"},
        "Slow Healing": {"bonus": 3, "description": "Costs double blood to heal"},
        "Fifteenth Generation": {"bonus": 4, "description": "Only 6 usable blood; max Discipline 3"},
        "Disease Carrier": {"bonus": 4, "description": "Blood carries lethal disease"},
        "Deaf": {"bonus": 4, "description": "Cannot hear"},
        "Mute": {"bonus": 4, "description": "Cannot speak"},
        "Thin Blood": {"bonus": 4, "description": "All blood costs doubled; cannot blood bond"},
        "Flesh of the Corpse": {"bonus": 5, "description": "Damage remains visible"},
        "Infertile Vitae": {"bonus": 5, "description": "Cannot create childer"},
        "Blind": {"bonus": 6, "description": "Cannot see; +2 difficulty on Dex rolls"}
    },
    "Mental": {
        "Deep Sleeper": {"bonus": 1, "description": "+2 difficulty to wake during day"},
        "Impatient": {"bonus": 1, "description": "+1 difficulty when waiting required"},
        "Nightmares": {"bonus": 1, "description": "Plagued by dreams; diff 7 Willpower or lose die"},
        "Phobia (mild)": {"bonus": 1, "description": "Fear of something avoidable"},
        "Short Fuse": {"bonus": 2, "description": "+2 difficulty to resist frenzy"},
        "Shy": {"bonus": 2, "description": "+1 difficulty on Social with strangers"},
        "Soft-Hearted": {"bonus": 2, "description": "Cannot witness suffering without acting"},
        "Speech Impediment": {"bonus": 2, "description": "+2 difficulty on verbal communication"},
        "Territorial": {"bonus": 2, "description": "Must defend domain or lose Willpower"},
        "Vengeful": {"bonus": 2, "description": "Must seek revenge for slights"},
        "Amnesia": {"bonus": 2, "description": "No memory of mortal life"},
        "Lunacy": {"bonus": 2, "description": "Moon phases affect behavior"},
        "Conspicuous Consumption": {"bonus": 3, "description": "Must eat hearts or other organs"},
        "Phobia (severe)": {"bonus": 3, "description": "Debilitating fear"},
        "Weak-Willed": {"bonus": 3, "description": "+2 difficulty to resist Dominate; cannot spend WP"},
        "Guilt-Wracked": {"bonus": 4, "description": "Cannot feed without losing Willpower"}
    },
    "Social": {
        "Dark Secret": {"bonus": 1, "description": "Secret that would ruin you if revealed"},
        "Expendable": {"bonus": 1, "description": "Others see you as disposable"},
        "Infamous Sire": {"bonus": 1, "description": "Your sire has a bad reputation"},
        "Mistaken Identity": {"bonus": 1, "description": "Confused with someone troublesome"},
        "Sire's Resentment": {"bonus": 1, "description": "Your sire dislikes you"},
        "Enemy": {"bonus": 1, "description": "Someone actively works against you"},
        "Hunted": {"bonus": 4, "description": "Hunted by a dangerous enemy"},
        "Outcast": {"bonus": 2, "description": "Shunned by Kindred society"},
        "Clan Enmity": {"bonus": 2, "description": "A Clan dislikes you"},
        "Notoriety": {"bonus": 3, "description": "Bad reputation; -2 dice on Social"},
        "Probationary Sect Member": {"bonus": 4, "description": "Not fully trusted by Sect"}
    },
    "Supernatural": {
        "Touch of Frost": {"bonus": 1, "description": "Your touch is supernaturally cold"},
        "Cursed": {"bonus": 1, "description": "Minor supernatural bad luck"},
        "Cast No Reflection": {"bonus": 1, "description": "No reflection (not Lasombra)"},
        "Eerie Presence": {"bonus": 2, "description": "Animals and children sense wrongness"},
        "Repelled by Crosses": {"bonus": 3, "description": "Repelled by holy symbols"},
        "Can't Cross Running Water": {"bonus": 3, "description": "Cannot cross running water"},
        "Haunted": {"bonus": 3, "description": "A ghost torments you"},
        "Light-Sensitive": {"bonus": 3, "description": "Extra damage from sunlight"},
        "Grip of the Damned": {"bonus": 4, "description": "Cannot release bite until vessel is drained"},
        "Dark Fate": {"bonus": 5, "description": "Doomed to a terrible end"}
    }
}

# ============================================================================
# GENERATION
# ============================================================================

GENERATION_TRAITS = {
    # Generation: (blood_pool_max, blood_per_turn, trait_max)
    # trait_max applies to Attributes, Abilities, Disciplines, and Backgrounds
    15: (6, 1, 5),   # Thin-blooded
    14: (8, 1, 5),   # Thin-blooded
    13: (10, 1, 5),  # Standard neonates
    12: (11, 1, 5),
    11: (12, 1, 5),
    10: (13, 1, 5),
    9: (14, 2, 5),
    8: (15, 3, 5),
    7: (20, 4, 6),
    6: (30, 6, 7),
    5: (40, 8, 8),
    4: (50, 10, 9)
}

# ============================================================================
# CHARACTER CREATION RULES
# ============================================================================

CREATION_RULES = {
    "attributes": {
        "primary": 7,
        "secondary": 5,
        "tertiary": 3,
        "base": 1  # All attributes start at 1 (except Nosferatu Appearance)
    },
    "abilities": {
        "primary": 13,
        "secondary": 9,
        "tertiary": 5,
        "max_at_creation": 3
    },
    "disciplines": 3,
    "backgrounds": 5,
    "virtues": 7,  # Plus 1 base in Conscience and Self-Control
    "freebie_points": 15,
    "max_flaw_points": 7
}

FREEBIE_COSTS = {
    "attribute": 5,
    "ability": 2,
    "discipline": 7,
    "background": 1,
    "virtue": 2,
    "humanity": 2,
    "willpower": 1
}

EXPERIENCE_COSTS = {
    "new_ability": 3,
    "new_discipline": 10,
    "new_path": 7,  # Necromancy or Thaumaturgy
    "attribute": 4,  # current rating x 4
    "ability": 2,  # current rating x 2
    "clan_discipline": 5,  # current rating x 5
    "other_discipline": 7,  # current rating x 7
    "caitiff_discipline": 6,  # current rating x 6
    "secondary_path": 4,  # current rating x 4
    "virtue": 2,  # current rating x 2
    "humanity": 2,  # current rating x 2
    "willpower": 1  # current rating x 1
}

# ============================================================================
# SAMPLE CONCEPTS
# ============================================================================

CONCEPTS = [
    "Criminal", "Drifter", "Entertainer", "Investigator", "Kid",
    "Outsider", "Politician", "Professional", "Punk", "Reporter",
    "Scientist", "Socialite", "Soldier", "Street Person", "Worker"
]

# ============================================================================
# PATHS OF ENLIGHTENMENT (Alternative to Humanity)
# ============================================================================

PATHS = {
    "Humanity": {
        "virtues": ["Conscience", "Self-Control"],
        "description": "The default path - retaining one's human morality"
    },
    "Path of Blood": {
        "virtues": ["Conviction", "Self-Control"],
        "description": "Assamite philosophy of diablerie and service to Haqim"
    },
    "Path of Bones": {
        "virtues": ["Conviction", "Self-Control"],
        "description": "Giovanni philosophy focused on death and its secrets"
    },
    "Path of Caine": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Sabbat path venerating the Dark Father"
    },
    "Path of Cathari": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Path of sensual indulgence and forbidden pleasures"
    },
    "Path of Death and the Soul": {
        "virtues": ["Conviction", "Self-Control"],
        "description": "Scholarly pursuit of death's meaning"
    },
    "Path of Evil Revelations": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Dark path of demonic exploration"
    },
    "Path of Feral Heart": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Gangrel path embracing the Beast"
    },
    "Path of Honorable Accord": {
        "virtues": ["Conscience", "Self-Control"],
        "description": "Martial code of honor and loyalty"
    },
    "Path of Lilith": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Path venerating the Dark Mother"
    },
    "Path of Metamorphosis": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Tzimisce path of transcendence through transformation"
    },
    "Path of Night": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Lasombra path embracing vampiric nature"
    },
    "Path of Paradox": {
        "virtues": ["Conviction", "Self-Control"],
        "description": "Ravnos path of cosmic illusion"
    },
    "Path of Power and the Inner Voice": {
        "virtues": ["Conviction", "Instinct"],
        "description": "Path of personal power and ambition"
    },
    "Path of Typhon": {
        "virtues": ["Conviction", "Self-Control"],
        "description": "Setite path of corruption and Set's return"
    }
}

