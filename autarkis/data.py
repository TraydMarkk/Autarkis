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
    "Thaumaturgy", "Vicissitude",
    # Bloodline Disciplines
    "Daimoinon", "Sanguinus", "Melpominee", "Flight", "Visceratika",
    "Mytherceria", "Obeah", "Thanatosis", "Temporis", "Spiritus",
    "Ogham", "Bardo"
]

# Blood Magic Powers organized by category
# Based on V20 Core Rulebook and legacy blood magic systems
# Includes paths, rituals, countermagic, and other power types
BLOOD_MAGIC_PATHS = {
    "Thaumaturgy - Paths": {
        "Path of Blood": "The fundamental path of Thaumaturgy, dealing with manipulation of Kindred vitae.",
        "Path of Conjuring": "Summoning objects from thin air through blood magic.",
        "Path of Corruption": "Mental and spiritual manipulation, twisting subjects' actions and morals.",
        "Path of Mars": "Combat-focused path enhancing physical prowess and battle capabilities.",
        "Path of Technomancy": "Control and manipulation of technology through blood magic.",
        "Path of the Father's Vengeance": "Path focused on retribution and divine punishment.",
        "Green Path": "Manipulation of plant matter and vegetation.",
        "Hands of Destruction": "Path of decay and destruction, commonly practiced by Sabbat thaumaturges.",
        "Lure of Flames": "Conjuring mystical flames and fire manipulation.",
        "Movement of the Mind": "Telekinetic manipulation of objects and flight.",
        "Neptune's Might": "Control and manipulation of water.",
        "Weather Control": "Manipulation of weather patterns and atmospheric conditions.",
        "Path of Blood's Curse": "Cursing enemies through blood magic.",
        "Path of Focused Mind": "Mental enhancement and psychic abilities.",
        "Path of Spirit Manipulation": "Control over spirits and otherworldly entities.",
        "Path of Transmutation": "Transforming matter through blood magic.",
        "Elemental Mastery": "Control over and communion with inanimate objects and elements."
    },
    "Thaumaturgy - Countermagic": {
        "Thaumaturgical Countermagic": "Resistance to Thaumaturgy powers and rituals."
    },
    "Necromancy - Paths": {
        "Sepulchre Path": "Primary Necromancy path dealing with ghosts and the Underworld.",
        "Bone Path": "Manipulation of bones and skeletal remains.",
        "Ash Path": "Dangerous path dealing with destruction and decay of the dead.",
        "Cenotaph Path": "Path focused on memorials and remembrance of the dead.",
        "Corpse in the Monster": "Path dealing with animated dead and zombies.",
        "Grave's Decay": "Path of decomposition and rot.",
        "Mortuus Path": "Path of death and the transition to undeath.",
        "Path of the Four Humors": "Path based on ancient medical theory of bodily fluids.",
        "Vitreous Path": "Path dealing with glass and crystalline structures of the dead."
    },
    "Assamite Sorcery (Dur-An-Ki) - Paths": {
        "Path of Blood": "Assamite variant of blood manipulation.",
        "Path of Alchemy": "Transmutation and creation of alchemical substances.",
        "Path of Elemental Mastery": "Control over earth, air, fire, and water.",
        "Path of the Scorpion": "Poison and venom manipulation.",
        "Path of Shadows": "Manipulation of darkness and shadows.",
        "Path of the Warrior's Blade": "Enhancement of weapons and combat prowess."
    },
    "Koldunic Sorcery - Paths": {
        "Way of Earth": "Control over earth, stone, and the ground. Also known as Path of Earth.",
        "Way of Wind": "Manipulation of wind and air currents. Also known as Path of Air.",
        "Way of Fire": "Control over flames and heat. Also known as Path of Fire.",
        "Way of Water": "Manipulation of water and liquids. Also known as Path of Water.",
        "Way of Spirit": "Communication and control with land spirits. Also known as Path of Spirit.",
        "Path of Earth": "Control over earth, stone, and the ground (alternate name for Way of Earth).",
        "Path of Air": "Manipulation of wind and air currents (alternate name for Way of Wind).",
        "Path of Fire": "Control over flames and heat (alternate name for Way of Fire).",
        "Path of Water": "Manipulation of water and liquids (alternate name for Way of Water).",
        "Path of Spirit": "Communication and control with land spirits (alternate name for Way of Spirit)."
    },
    "Sadhana - Paths": {
        "Path of Prana": "Control over life force and energy.",
        "Path of the Elements": "Manipulation of the five elements (earth, water, fire, air, ether).",
        "Path of the Sacred Flame": "Divine fire and purification."
    },
    "Akhu - Paths": {
        "Divine Hand": "Sympathetic magic - actions on models affect the real objects or people.",
        "Immanence of Set": "Commune with the essence of Set and use some of the god's abilities.",
        "Path of Duat": "Conjure attributes of the Egyptian netherworld and inflict them upon enemies.",
        "Path of the Dry Nile": "Also known as Blinding Chango, curse targets creating harmful effects.",
        "Revelations of Duat": "Tap into gifts of Necromancy through Egyptian death magic.",
        "Revelations of Eden": "Break down the will and faith of victims, allowing room for Set/Sutekh.",
        "Revelations of Midgard": "Draw on inner faith to bolster ghouls, beasts, and mortal servants.",
        "Snake Inside": "Also known as Zarabanda's Malice, induces self-destructive tendencies.",
        "Soul of the Serpent": "Path dealing with transformation and serpents.",
        "Ushabti": "Path for creating and controlling servant constructs.",
        "Alchemy": "Transmutation and creation of alchemical substances.",
        "Path of Ptah": "Path of creation and craftsmanship.",
        "The False Heart": "Path of deception and false appearances.",
        "Sebau's Touch": "Path of corruption and decay.",
        "Path of Thoth": "Path of knowledge and wisdom.",
        "Valor of Sutekh": "Path of strength and combat prowess.",
        "Vengeance of Khnum": "Path of retribution and punishment.",
        "Path of Anubis": "Path of death and judgment.",
        "The Breath of Set": "Path of Set's divine breath and power.",
        "Whisper of Quiet Stone": "Path of silence and stealth."
    },
    "Nahuallotl - Paths": {
        "Flower of the Divine Liquor": "Equivalent to Path of Blood, manipulation of Kindred vitae.",
        "Secret Ways of Tezcatlipoca": "Equivalent to Path of Corruption, moral and spiritual degradation.",
        "Huehueteotl's Glory": "Equivalent to Lure of Flames, conjuration and control of fire.",
        "Rites of Tezcatlipoca": "Equivalent to Spirit Manipulation, interaction and control of spirits.",
        "Breath of Quetzalcoatl": "Equivalent to Weather Control, influence over weather patterns.",
        "Lash of Xipe Totec": "Unique path enabling control over pain and suffering."
    },
    "Voudoun (Wanga) - Paths": {
        "Orisha's Fortune": "Manipulates luck and fate through divination.",
        "The Flow of Ashe": "Channels spiritual energy for various effects.",
        "Voice of the Wild": "Communicates with and commands animals.",
        "Snake Inside": "Also known as Zarabanda's Malice, induces self-destructive tendencies.",
        "The Dry Nile": "Path shared with Akhu, deals with desiccation and drought.",
        "Lure of Flames": "Conjures and controls fire (shared with Thaumaturgy).",
        "Path of Blood": "Manipulates vitae (shared with Thaumaturgy).",
        "Path of Conjuring": "Materializes objects from thin air (shared with Thaumaturgy).",
        "Path of Corruption": "Seduces and corrupts others (shared with Thaumaturgy).",
        "Path of Curses": "Inflicts misfortune upon targets.",
        "Spirit Manipulation": "Interacts with and controls spirits (shared with Thaumaturgy).",
        "Thaumaturgical Weather Control": "Influences weather patterns (shared with Thaumaturgy)."
    },
    "Dark Thaumaturgy - Paths": {
        "Fires of the Inferno": "Conjures destructive green balefire from Hell.",
        "Path of Phobos": "Manifests a target's worst fears.",
        "Taking of the Spirit": "Drains the willpower of victims.",
        "Path of Pain": "Mastery over inflicting and experiencing physical pain.",
        "Path of Pleasure": "Creates artificial, addictive pleasure sensations.",
        "Path of the Defiler": "Focuses on mystical corruption and moral degradation.",
        "Path of the Unspoken": "Acquires knowledge through blasphemous means.",
        "Path of Pestilence": "Creates and spreads disease.",
        "Path of the Levinbolt": "Summons and controls lightning.",
        "Path of Transitus Velociter": "Focuses on rapid movement and teleportation.",
        "Rego Calatio": "Summons and binds demonic entities.",
        "Rego Dolor": "Controls and inflicts pain.",
        "Rego Manes": "Manipulates spirits of the dead.",
        "Rego Venalis": "Influences desires and lusts.",
        "Tyranny of the Wyrm": "Exerts control over corruptive forces.",
        "Video Nefas": "Grants visions of forbidden knowledge."
    },
    "Sielanic Thaumaturgy - Paths": {
        "Path of Blood": "Setite variant of blood manipulation.",
        "Path of Corruption": "Setite variant focusing on moral degradation.",
        "Path of Curses": "Inflicts misfortune and harm through curses.",
        "Path of the Serpent": "Unique Setite path dealing with transformation and serpents.",
        "Path of Shadows": "Manipulation of darkness and shadows.",
        "Path of the Wyrm": "Control over corruptive forces."
    },
    "Anarch Sorcery - Paths": {
        "Path of Blood": "Anarch variant of blood manipulation.",
        "Path of Rebellion": "Focuses on breaking bonds and freeing others.",
        "Path of the Free": "Enhances freedom and independence.",
        "Path of the People": "Connects with and empowers mortals.",
        "Path of Revolution": "Influences social change and upheaval."
    },
    "Sabbat Sorcery - Paths": {
        "Biothaumaturgical Experimentation": "Sabbat path focused on biological manipulation and experimentation through blood magic."
    }
}

# ============================================================================
# RITUALS
# Organized by category and level
# Based on White Wolf Wiki "List of * Rituals" pages
# Setite Sorcery = Akhu for this purpose
# ============================================================================

RITUALS = {
    "Thaumaturgy": {
        "Level 1": [
            "Bind the Accusing Tongue",
            "Blood Rush",
            "Communicate with Kindred Sire",
            "Defense of the Sacred Haven",
            "Deflection of Wooden Doom",
            "Devil's Touch",
            "Domino of Life",
            "Engaging the Vessel of Transference",
            "Illuminate the Trail of Prey",
            "Incantation of the Shepherd",
            "Purity of Flesh",
            "Wake with Evening's Freshness",
            "Ward versus Ghouls",
            "Ward versus Kindred",
            "Ward versus Lupines",
            "Ward versus Spirits"
        ],
        "Level 2": [
            "Blood Walk",
            "Donning the Mask of Shadows",
            "Flesh of Fiery Touch",
            "Warding Circle Versus Ghouls",
            "Machine Blitz",
            "Sanguine Assistant",
            "Clinging of the Insect",
            "Firewalker",
            "Incorporeal Passage"
        ],
        "Level 3": [
            "Escape to a True Friend",
            "Eyes of the Nighthawk",
            "Principal Focus of Vitae Infusion",
            "Ritual of the Bitter Rose",
            "Ritual of the Unearthed Fetter",
            "Shaft of Belated Quiescence",
            "Soul of the Homunculus"
        ],
        "Level 4": [
            "Ward versus Demons",
            "Ward versus Fae",
            "Ward versus Mages",
            "Ward versus Vampires",
            "Ward versus Wraiths",
            "Blood Contract",
            "Enochian Rite"
        ],
        "Level 5": [
            "Ritual of the Unholy Mask",
            "Ritual of the Unseen Hound",
            "Ritual of the Unwilling Sacrifice",
            "Ritual of the Waking",
            "Ritual of the Warding",
            "Ritual of the Withering",
            "Ritual of the Wraith's Touch",
            "Ritual of the Wyrm's Curse",
            "Ritual of the Wyrm's Touch",
            "Ritual of the Wyrm's Wrath"
        ]
    },
    "Necromancy": {
        "Level 1": [
            "Eyes of the Dead",
            "Ritual of the Smoking Mirror"
        ],
        "Level 2": [
            "Ritual of Pochtli",
            "Tempesta Scudo"
        ],
        "Level 3": [
            "Esilio",
            "Ritual of the Unearthed Fetter"
        ],
        "Level 4": [
            "Ritual of Xipe Totec"
        ],
        "Level 5": []
    },
    "Akhu (Setite Sorcery)": {
        "Level 1": [
            "Mirror of the Gods",
            "Shroud of Day",
            "Brother's Eyes",
            "Strength of the Vanquished",
            "Severance"
        ],
        "Level 2": [],
        "Level 3": [],
        "Level 4": [],
        "Level 5": []
    },
    "Assamite Sorcery (Dur-An-Ki)": {
        "Level 1": [
            "From Marduk's Throat"
        ],
        "Level 2": [],
        "Level 3": [],
        "Level 4": [],
        "Level 5": []
    },
    "Nahuallotl": {
        "Level 1": [
            "Mirror of the Gods"
        ],
        "Level 2": [
            "Shroud of Day"
        ],
        "Level 3": [
            "Brother's Eyes"
        ],
        "Level 4": [
            "Strength of the Vanquished"
        ],
        "Level 5": [
            "Severance"
        ]
    },
    "Voudoun (Wanga)": {
        "Level 1": [],
        "Level 2": [
            "Armor of Diamond Serenity",
            "Water Walking",
            "Ash of Agni's Curse",
            "Garimaa",
            "Animaa"
        ],
        "Level 3": [
            "Destiny's Call",
            "Leper's Curse",
            "Milk of Puutanaa"
        ],
        "Level 4": [
            "Aurava",
            "Warded Womb"
        ],
        "Level 5": [
            "Transcendentally Satisfying Body-Filling"
        ]
    },
    "Dark Thaumaturgy": {
        "Level 1": [
            "Aport Object",
            "Bind the Familiar",
            "Blood Imp"
        ],
        "Level 2": [
            "Bind the Interloper",
            "Haunting Memories"
        ],
        "Level 3": [
            "Bring Forth the Hell Beast",
            "Call Forth the Host",
            "Into the Abyss",
            "Lethean Chains"
        ],
        "Level 4": [
            "Close the Ways",
            "Curse of Oedipus",
            "Plague's Secret Domain",
            "Sign of the Moon",
            "Sign of the Wraith",
            "Soul Leech"
        ],
        "Level 5": [
            "Bind Tivillio",
            "Dismiss Tivillio",
            "Felis Negrum",
            "Spectral Mask",
            "Bloody Bones"
        ]
    },
    "Sielanic Thaumaturgy": {
        "Level 1": [],
        "Level 2": [],
        "Level 3": [],
        "Level 4": [],
        "Level 5": []
    },
    "Anarch Sorcery": {
        "Level 1": [],
        "Level 2": [],
        "Level 3": [],
        "Level 4": [],
        "Level 5": []
    },
    "Koldunic Sorcery": {
        "Level 1": [],
        "Level 2": [],
        "Level 3": [],
        "Level 4": [],
        "Level 5": []
    },
    "Sadhana": {
        "Level 1": [],
        "Level 2": [],
        "Level 3": [],
        "Level 4": [],
        "Level 5": []
    }
}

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
# BLOODLINES
# ============================================================================

BLOODLINES = {
    "Baali": {
        "nickname": "Demons",
        "sect": "Independent",
        "disciplines": ["Daimoinon", "Obfuscate", "Presence"],
        "weakness": "Cannot bear to look upon or handle objects of any faith. Touching them burns their flesh. True Faith effects are doubled.",
        "description": "Infernalists who made a pact with dark forces"
    },
    "Blood Brothers": {
        "nickname": "Frankensteins",
        "sect": "Sabbat",
        "disciplines": ["Fortitude", "Potence", "Sanguinus"],
        "weakness": "Cannot Embrace. If they attempt it, the mortal simply dies. Members of a circle feel each other's pain.",
        "description": "Sabbat shock troops created by Tremere and Tzimisce sorcerers"
    },
    "Daughters of Cacophony": {
        "nickname": "Sirens",
        "sect": "Independent",
        "disciplines": ["Fortitude", "Melpominee", "Presence"],
        "weakness": "Hear music constantly. Perception difficulties +2. Alertness max 3.",
        "description": "Singers who base their unlives on song"
    },
    "Gargoyles": {
        "nickname": "Slaves, Rockheads",
        "sect": "Camarilla",
        "disciplines": ["Flight", "Fortitude", "Potence", "Visceratika"],
        "weakness": "Appearance 0. Highly susceptible to mind control (Willpower -2 vs. such powers).",
        "description": "Tremere-created quasi-Kindred, now free"
    },
    "Harbingers of Skulls": {
        "nickname": "Lazarenes",
        "sect": "Sabbat",
        "disciplines": ["Auspex", "Fortitude", "Necromancy"],
        "weakness": "Appearance 0. Always look like shriveled corpses. Automatically fail Appearance rolls.",
        "description": "Elder vampires who emerged from torpor to join the Sabbat"
    },
    "Kiasyd": {
        "nickname": "Weirdlings",
        "sect": "Sabbat",
        "disciplines": ["Dominate", "Mytherceria", "Obtenebration"],
        "weakness": "Allergy to iron. Touching iron requires frenzy roll. Cold iron weapons cause aggravated damage.",
        "description": "Lasombra bloodline with strange fae-like heritage"
    },
    "Nagaraja": {
        "nickname": "Flesh-Eaters",
        "sect": "Independent",
        "disciplines": ["Auspex", "Dominate", "Necromancy"],
        "weakness": "Require raw flesh in addition to blood. Lose 1 die from Physical pools per night without flesh.",
        "description": "Flesh-eating witches with necromantic powers"
    },
    "Salubri": {
        "nickname": "Cyclops, Soulsuckers",
        "sect": "Independent",
        "disciplines": ["Auspex", "Fortitude", "Obeah"],
        "weakness": "Difficulty feeding on unwilling vessels. Lose 1 Willpower if attempted.",
        "description": "Once a true Clan, now nearly extinct healers and warriors"
    },
    "Samedi": {
        "nickname": "Stiffs",
        "sect": "Independent",
        "disciplines": ["Fortitude", "Obfuscate", "Thanatosis"],
        "weakness": "Appearance 0. Resemble rotting corpses. Automatically fail Appearance rolls.",
        "description": "Vodoun death vampires from the Caribbean"
    },
    "True Brujah": {
        "nickname": "Sages",
        "sect": "Independent",
        "disciplines": ["Potence", "Presence", "Temporis"],
        "weakness": "Lose emotional capacity. Conscience/Conviction rolls +2 difficulty. Humanity/Path costs double XP.",
        "description": "Claim to be the true Brujah, before Troile's diablerie"
    },
    "Ahrimanes": {
        "nickname": "Cats",
        "sect": "Independent",
        "disciplines": ["Animalism", "Presence", "Spiritus"],
        "weakness": "Blood is inert. Cannot create childer or blood bonds. Cannot create ghouls.",
        "description": "Female Gangrel who underwent magical transformation"
    },
    "Anda": {
        "nickname": "Tartars",
        "sect": "Independent",
        "disciplines": ["Animalism", "Fortitude", "Protean"],
        "weakness": "Gain animal features from frenzy (every other frenzy). Dice pools halved after 3 days in same area.",
        "description": "Gangrel offshoot who protected Mongol tribes"
    },
    "Cappadocians": {
        "nickname": "Graverobbers",
        "sect": "None (extinct)",
        "disciplines": ["Auspex", "Fortitude", "Necromancy"],
        "weakness": "Deathly pallor that worsens with age. Elder Cappadocians show shriveled skin.",
        "description": "Former Clan destroyed by the Giovanni, focused on death and undeath"
    },
    "Children of Osiris": {
        "nickname": "None",
        "sect": "Independent Sect",
        "disciplines": ["Bardo"],  # Plus original clan disciplines
        "weakness": "As appropriate for original Clan",
        "description": "Kindred who renounce their Clans to seek Golconda"
    },
    "Lamia": {
        "nickname": "Gorgons",
        "sect": "None (extinct)",
        "disciplines": ["Fortitude", "Necromancy", "Potence"],
        "weakness": "Bite carries 'Seed of Lilith' disease. Victims must roll Stamina (diff 6-8) or contract fatal pox.",
        "description": "Cappadocian bloodline of female bodyguards, now extinct"
    },
    "Lhiannan": {
        "nickname": "Druids",
        "sect": "None (extinct)",
        "disciplines": ["Animalism", "Ogham", "Presence"],
        "weakness": "Part nature spirit. Auspex detection -2 difficulty. Dice pools -1 per week away from territory.",
        "description": "Gangrel bloodline bonded with forest spirits, now extinct"
    },
    "Noiad": {
        "nickname": "Wanderers",
        "sect": "None (extinct)",
        "disciplines": ["Animalism", "Auspex", "Protean"],
        "weakness": "Cannot drink from animals. Can only feed from mortals or Cainites.",
        "description": "Gangrel offshoot who protected the Samí people, now extinct"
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
    },
    "Legacy": {
        "Rune Wise": {"cost": 5, "description": "This merit allows certain sorcery paths from Sorcerer to be taken. From the old Wolves of the Sea book."}
    },
    "Clan-Specific": {
        # Assamite
        "Sectarian Ally": {"cost": 1, "description": "You have a close friend in one of the Kindred sects. Your ally can help you navigate the currents of their sect, but they might want something in exchange from time to time."},
        "Thousand Meter Killer": {"cost": 1, "description": "You have proven yourself worthy to join the Thousand Meter Club through your remarkable skill with the sniper rifle. The difficulty of all rolls associated with sniping is reduced by -1. You also double the normal range when using a sniper rifle as a weapon."},
        # Brujah
        "Fury's Focus": {"cost": 3, "description": "Brujah who have devoted themselves to mastering their frenzies through the Path of Entelechy sometimes find tangible benefits. You may briefly delay the full onset of frenzy. Spend a Willpower point at the onset of frenzy and roll your Entelechy rating (difficulty one higher than the original roll to resist frenzy). You still frenzy, but control your character's actions for one turn per success. When control ends, degeneration roll difficulties are reduced by the number of successes rolled, to a minimum difficulty of 4. Prerequisite: Path of Entelechy."},
        "Dynamic Personality": {"cost": 5, "description": "Your natural charisma draws mortals to you like groupies to a rock star. You can purchase new Backgrounds with experience points at the end of each story. Available Backgrounds are Allies, Contacts, Herd, Retainers, and each new dot costs the current rating in experience points."},
        # Followers of Set
        "Drug Resistance": {"cost": 2, "description": "You are unusually resistant to alcohol, narcotics, and similar addictive substances. You can pretend to be far more under the influence than you are. All rolls to resist the effects of such substances are at -2 difficulty."},
        "Addictive Blood": {"cost": 3, "description": "Your blood is especially delicious to others, Kindred or kine. Whoever tastes your blood must, during any subsequent scenes that they meet you, drink again or spend a Willpower point to avoid the pangs of craving. These cravings add +2 difficulty to any Mental or Social rolls. Setites with this Merit find it much easier to blood bond an opponent."},
        "Setite Initiate": {"cost": 5, "description": "You were Embraced into a Clan other than the Followers of Set, but have accepted the Setite religion and been formally inducted into the cult. You have access to Serpentis and Setite Blood Sorcery (though you pay out-of-Clan costs to learn them). You may even study one of their Paths of Enlightenment."},
        # Gangrel
        "Hive-Minded": {"cost": 1, "description": "Your Animalism works on insects and other creepy-crawlies in addition to mammalian animals. If you select the two-point version, your Protean forms may take the form of an insectoid swarm rather than a single creature (though the swarm must be of a size equivalent to a wolf or a bat, as appropriate)."},
        "Skald": {"cost": 2, "description": "Anytime you make an Occult roll to know a fact about vampiric history, you may add a die to your dice pool. Further, you have exceptional memory for oral histories, and you are a quick study when it comes to memorizing large amounts of rote information."},
        "Lesser Mark of the Beast": {"cost": 4, "description": "Common to the Gangrel known as the Knights of Avalon, you are able to control how your Beast manifests. Whenever you would gain an animalistic feature, roll your current Willpower (difficulty 12 - Humanity rating, maximum 9). If successful, you manage to channel your humanity to avoid gaining an animalistic feature. However, your Beast is further from you, making you at +2 difficulty to rolls involving Animalism or Protean for the rest of the evening. Vampires on a Path of Enlightenment lose all access to this Merit."},
        "Totemic Change": {"cost": 5, "description": "Your Protean forms are flexible; you may choose a different animal form each time you change shape. The form you choose each time must follow all the conventions and rules of standard Protean animal shapes; you simply may choose to appear as a different animal each time you take Beast Form."},
        # Giovanni
        "Cannibal": {"cost": 1, "description": "Human meat brings you great joy. It can be baked, fried, or even raw, and you can tuck right in, and even gain sustenance. In addition to the blood points every human can provide, you can cannibalize a mortal and gain even more. An average human can provide up to seven helpings of meat (one per health level). Each helping provides you with one blood point."},
        "Consanguineous Resistance": {"cost": 1, "description": "Your character cannot be blood bound by anyone who shares his mortal bloodline. That is, if you were born into the Giovanni family, you cannot be bound by anyone else who was born a Giovanni, though you can still be bound by, say, a Pisanob of the Giovanni Clan, or by Kindred of any other Clan."},
        "Mortuario": {"cost": 2, "description": "You died and were Embraced using the Ferryman's Recall ritual. The Embrace left you with the scars of your death, eternal tracework reminders of your trip to the other side. You retain the scars of every experience. However, your time across the Shroud gave you a natural feel for necromantic blood magic. The difficulties of all Necromancy rolls are reduced by two. This trait costs 4 points for characters who already have an appearance of 0 (such as Samedi and the Harbingers of Skulls), or 2 points for any other Kindred."},
        "Sanguine Incongruity": {"cost": 5, "description": "You do not bear the traditional Giovanni Clan weakness, the so-called Curse of Lamia; your Kiss causes no more damage than the blood loss itself. These vampires acquire a peculiar pallor upon their Embrace, however — they look like corpses, and no amount of blood ingestion can flush their features. As a result, all rolls involving a Social attribute (Charisma, Manipulation, or Appearance) are at +1 difficulty."},
        # Lasombra
        "Court Favorite": {"cost": 1, "description": "While the Courts of Blood are usually difficult to sway, you have become very good at shifting the balance. Any roll made that will affect the decision in a Court of Blood is granted a bonus or penalty (whichever is in your favor) in dice equal to the level you have of this Merit. (1-5pt Merit)"},
        "Eyes of Shadow": {"cost": 1, "description": "There is something about your eyes that makes you look dark and dangerous. Making eye contact with you is like staring into the Abyss. The difficulty for any Intimidation roll is reduced by the number of points in this Merit (to a minimum of 2). (1-4pt Merit)"},
        "Bigger Boys Came": {"cost": 2, "description": "When someone uses their contacts to their advantage, you can try to use yours to overrule them. You might get an editor to quash a reporter's story, or get a gang boss to stop his thugs taking down a rival. To do this you must make a roll using Manipulation + Contacts (difficulty 8). If you can get more successes than the Contacts rating of your opponent, their contacts fail to come through for them."},
        "Call of the Sea": {"cost": 2, "description": "There is something about the sea that makes you feel at home. You are in tune with the tides and rhythm of the ocean. When on a boat in the ocean or on a river, you may add a die to all your dice pools except for Disciplines."},
        "Controllable Night Sight": {"cost": 2, "description": "Your night vision is extraordinarily good, even for a vampire. The deepest shadows are like looking into a well-lit room for you. However, in normal light or bright conditions, you have to switch back to less-sensitive vision, or the weakest light quickly blinds you. While your night sight is active, you suffer no penalties for the dark and can see perfectly well."},
        "Secret Stash": {"cost": 2, "description": "You have several resources, sleeper agents, or followers hidden away for a rainy day. For each level of this Merit you have one unassigned background point 'sitting in storage' (2 gives you one point, 3 gives you two points, and so on). At any time, you may spend as many of them as you like to increase your level in Allies, Contacts, Herd, Influence, Mentor, Resources, or Retainers. Once spent, the points remain assigned permanently. (2-5pt Merit)"},
        "Aura of Command": {"cost": 3, "description": "Whether you are good at barking orders or simply have a commanding tone, people tend to do what you tell them to do. When using the Leadership skill to get others to obey you, the difficulty is reduced by two."},
        "King or Queen of Shadow": {"cost": 4, "description": "It is hard to hold onto your Humanity within the Sabbat, or even simply as a vampire. Your ability to empathize with the kine makes it more difficult. However, you have found a way to draw strength from that empathy. Any degeneration checks you make while on Path of Humanity reduce their difficulty by two."},
        "Long-Term Planning": {"cost": 4, "description": "You never leave anything to chance; every action is a carefully considered stratagem. Once per session you may declare an action you are about to take is actually 'all part of your plan' and reduce its difficulty by two points. The Storyteller may veto the use of this ability on particular rolls."},
        "Instrument of God": {"cost": 5, "description": "Your self-confidence comes not from a belief in your own abilities, but due to a direct manifesto from the Lord. You have a divine purpose and He works through you. Whether it is because of your powerful will or an actual connection to the divine, you gain three additional dice to resist the powers of True Faith when they are used against you."},
        # Malkavian
        "Distracting Aura": {"cost": 2, "description": "Reading an aura using Auspex requires the viewer to focus on recurring patterns and colors to detect a target's emotional state. Because of the unique state of your psyche, your aura is even harder to read than most. All uses of Aura Perception are at a +2 difficulty against you."},
        "Prophetic Dreams": {"cost": 2, "description": "You have dreams during your daylight sleep. Dreams you remember. Sometimes, they even come true. Rather than regain a point of Willpower when you rest during the day, you may choose to have the Storyteller give your character a lucid dream featuring foreshadowing about upcoming events, characters, and situations."},
        "Cold Read": {"cost": 3, "description": "Whenever you meet someone for the first time, you may spend a number of points of Willpower equal to your Perception. For each point spent, you may ask the Storyteller one question about the character. The Storyteller must either answer truthfully or let you take the Willpower point back to avoid answering the question."},
        # Nosferatu
        "Foul Blood": {"cost": 1, "description": "Your blood is vile; in fact, it tastes so disgusting it requires a Willpower roll (difficulty 6) just to avoid gagging and retching after tasting it. If someone is foolish enough to attempt diablerie on you, they need to succeed in three (difficulty 9) Willpower rolls to go through with it."},
        "Lizard Limbs": {"cost": 1, "description": "Like a lizard, you are able to actually shed parts of your body. By spending a blood point and a little effort, you can detach a hand or foot, or even an arm or leg. This might be to escape bonds or a grapple. Unfortunately, the appendage will not reattach, and you will have to regrow that over time (usually a couple of days for a hand or foot, and a week for a limb)."},
        "Long Fingers": {"cost": 1, "description": "You have been blessed with unusually long and graceful fingers. This means you have an easier time with fine manipulation as well as grappling tasks, gaining an extra die when attempting such actions."},
        "Monstrous Maw": {"cost": 1, "description": "You have either oversized tusks for fangs, or a huge mouth full of sharp teeth. Whatever form it takes, your mouth is that of a monster. When attacking with a bite you do an additional point of damage. You may also add a die to your Intimidation dice pool when you smile."},
        "Piscine": {"cost": 1, "description": "Water is a far more comfortable environment for you, be it the sea or sewer effluent. Rolls involving swimming or underwater movement have their difficulty reduced by 1."},
        "Slimy": {"cost": 1, "description": "You secrete an ooze, which is as disgusting as it sounds. The ooze covers your entire body and soaks into your clothes. It makes you slippery and difficult to hold, requiring opponents to gain two more successes to grapple you. The dampness also makes you a little fire resistant, reducing your difficulty to soak fire damage by 1."},
        "Spawning Pool": {"cost": 1, "description": "You have a spawning pool of your own (or possibly donate heavily to the Clan's main pool). Creating such a pool takes time, and requires regular infusions of blood, at least six blood points a week for a year. The Merit grants its level as a dice pool bonus to the Nosferatu's use of Animalism in their home city, but only with animals considered vermin, such as rats and cockroaches. (1-3pt Merit)"},
        "Tunnel Rat": {"cost": 1, "description": "You are remarkably adept at moving through the underground tunnels that you call your home. When attempting to navigate, escape, or track through sewers and underground places you know, you gain an additional die for every point you have in this Merit. (1-5pt Merit)"},
        "Sleep Unseen": {"cost": 2, "description": "The power of Obfuscate usually requires you to concentrate at least a little. However, you are able to lock the power on, allowing you to sleep while remaining hidden. To do so requires the expenditure of another blood point, but it will last throughout the day's rest."},
        "Tough Hide": {"cost": 2, "description": "Your skin is much tougher than usual, possibly like that of a rhino or a lizard. This hide protects you against most normal damage, granting you an extra die when making a soak roll. However, this bonus does not apply against fire and sunlight."},
        "False Reflection": {"cost": 3, "description": "Even when using their Obfuscate abilities, Nosferatu still show up in their true form when noticed by machines, such as cameras or video surveillance. With this ability, the Nosferatu can extend their power to recorded images and media. However, as with Mask of the Thousand Faces, the original image isn't actually changed; it is just that people see it the way the Nosferatu wants it seen."},
        "Patagia": {"cost": 4, "description": "Your arms and legs have leathery flaps of skin between them, similar to that of a flying squirrel. While they make finding clothes a nightmare, they also allow you to glide for short distances, given enough height and a decent wind."},
        "Rugged Bad Looks": {"cost": 5, "description": "While you are still hideous, you are not quite as monstrous as most Nosferatu. You still have an appearance of 0, but you might pass for human in the right light. It is still a good idea to cover up and stay in the shadows, but the sight of you (or even the smell of you) is not an instant breach of the Masquerade."},
        # Ravnos
        "Antitoxin Blood": {"cost": 1, "description": "Although vampires are typically immune to mortal drugs and poisons, there are supernatural venoms that can affect Kindred physiology. A Ravnos with this Merit is immune to all forms of drugs and poisons, including the venoms and toxins of supernatural creatures or those created by supernatural powers."},
        "Brahmin": {"cost": 1, "description": "As a member of the Brahmin jati, you are a priest, artist, teacher, or other pillar of society. Once per session, if you fail an Academics or Expression roll, you may immediately reroll it. You do not have to purchase this Merit to be a member of the Brahmin jati, but only members of the Brahmin jati may have this Merit."},
        "Kshatriya": {"cost": 1, "description": "You are a member of the Kshatriya jati; perhaps you are a warrior, a descendant of rulers, or a member of the military. Once per session, you regain a Willpower when you successfully use a combat maneuver. You do not have to purchase this Merit to be a member of the Kshatriya jati, but only members of the Kshatriya jati may have this Merit."},
        "Legerdemain": {"cost": 1, "description": "You're extremely good at sleight of hand and other physical tricks. Difficulties when using Subterfuge for physical trickery, shell games, card tricks, and so forth, are decreased by two."},
        "Mute Devotion": {"cost": 1, "description": "Your Animalism carries an unusual side effect: it lingers in the minds of the beasts you speak with or control, lending them a certain resistance to others. When someone else attempts to command a creature you have previously controlled with Animalism, their difficulty levels are at +2."},
        "Vaishya": {"cost": 1, "description": "The Vaishya jati are tasked with utilizing influence, maintaining the human herds, and keeping finances. Once per session, you may call on one of your Backgrounds as if you had an extra dot in that Background (up to the normal maximum of 5). You do not have to purchase this Merit to be a member of the Vaishya jati, but only members of the Vaishya jati may have this Merit."},
        "Critters": {"cost": 2, "description": "You're excellent with animals — so much so that they constantly seek to befriend you. Wherever you go, the animals are happy to see you, and more often than not, happy to help you when you ask for their aid. You receive a bonus die on Social rolls to affect small animals. Further, once per game session, animals will bring you a useful piece of information or a small item relevant to events."},
        "Heart of Needles": {"cost": 3, "description": "Your natural abilities with illusions have rendered you particularly jaded and unimpressible. How can anything be as perfect as your own imagination? Because of this, your heart is harder than most, and you have a significant resistance to emotion control. All powers and Social challenges that attempt to manipulate you emotionally are made at a +2 difficulty."},
        # Toreador
        "Indelible": {"cost": 1, "description": "Whereas other vampires' bodies return to the state they were in at the Embrace each evening, any body modifications you get after the Embrace remain as they are until you actively spend a Willpower point to return your body to its tabula rasa state. This Merit applies to changes as simple as dying or cutting your hair to modifications as complicated as tattoos, piercings, or even small implants. If the Merit only allows for cosmetic alterations, it is worth 1 point. If it allows for more utilitarian alterations, such as RFID implants, then it is worth 2 points. (1 or 2pt Merit)"},
        "Impressive Restraint": {"cost": 2, "description": "When you haven't eaten, it can be torturous to be near mortals. The pounding thrum of blood through their veins does not leave you nearly as tempted as it might other Kindred. When opportunity presents itself, the difficulty of all Self-Control rolls to resist hunger are made against a -2 difficulty. Characters on Paths of Enlightenment that require Instinct cannot take this Merit."},
        "Master of the Masquerade": {"cost": 2, "description": "There are many small tics, nervous habits, and autonomous bodily functions (like breathing) that Kindred simply forget to do. You never let down your guard. The act of breathing remains unconscious habit to you, and you never lapse into that eerie statue-like stillness. Consequently, the difficulties of all Social rolls are lowered by one when interacting with mortals."},
        "Slowed Degeneration": {"cost": 5, "description": "Your Humanity is strong and can more easily withstand the Beast's assaults. You gain two additional dice on any Conscience roll. This degree of moral resilience allows a well-behaved vampire to lose Humanity at a much slower rate than would otherwise be possible. Only vampires following Humanity may take this Merit, and the Merit is lost forever in the event that the vampire takes up another Path of Enlightenment."},
        # Tremere
        "Embraced without the Cup": {"cost": 1, "description": "For some reason you did not drink the blood of the elders when you were inducted into Clan Tremere. More dangerously, it may have had no effect on you. As a result, you are not bound to the Clan the way most Tremere are. Should it be discovered, it will usually be corrected, but one might almost believe there was some purpose to this lapse."},
        "Secret Society Member": {"cost": 1, "description": "You have found and joined one of the many secret societies in Clan Tremere. Your character must be suitable to join, such as having Necromancy to join the Covenant. You might pick one of the societies listed here or create one of your own. While your society expects you to uphold its tenets and agenda, they can also be counted upon to back you up and help you increase your power within the pyramid."},
        "Keys to the Library": {"cost": 1, "description": "You have one of the most sought after positions in the chantry: a librarian. It is one of your duties to catalogue and maintain the magical lore kept in your chantry. This means you have complete access to it, and get to decide who can see it and who can't. A vast array of rituals and Thaumaturgical knowledge resides here. The cost of this merit is the same as the chantry's Library rating. (1-5pt Merit)"},
        "Outside Haven": {"cost": 2, "description": "You maintain your own private haven outside the chantry and Tremere control. Most Tremere are expected to rest in the chantry, where the Clan can keep an eye on them. However, you have been trusted with a little more privacy."},
        "Unmarked Antitribu": {"cost": 2, "description": "While you are part of the Sabbat and a traitor to House and Clan Tremere, somehow you remain unmarked by the antitribu curse. You are not easily recognized as a renegade Tremere, and the magic that burned so many of your brethren cannot target you. Further, other Sabbat members cannot judge you at a glance. Those of the Telyavelic bloodline can purchase this Merit at 2 points, while other Tremere pay 5 points. (2 or 5pt Merit)"},
        "Quartermaster": {"cost": 3, "description": "You are one of the Kindred responsible for maintaining and organizing the chantry's mundane supplies. You may take anything from the chantry's stores as defined by the chantry's Stores rating. While you will have to return or replace anything you borrow, you have access the whole range of equipment appropriate to the size of the chantry."},
        # Tzimisce
        "Bioluminescence": {"cost": 1, "description": "Perhaps through biological expertise, or perhaps by unlocking something primordial within, you have accessed the secrets of bioluminescence. Using Vicissitude, you may grant yourself (through Malleable Visage) or others (via Fleshcraft) the ability to emit a soft glow. With muscle control and practice, you can control the color and pattern of the illumination. Only characters with at least one dot of Vicissitude may purchase this Merit."},
        "Pain Tolerance": {"cost": 2, "description": "Maybe you are a badass or shut off your nerves through Vicissitude. Maybe your sire put you through so many intricate hells that it would be tough for anyone else to compete. Regardless, at Hurt or Injured, you suffer no wound penalties, though you still suffer full penalties at Wounded and below. You must have a Conviction or Courage rating of 3 or more to take this Merit."},
        "Dracon's Temperament": {"cost": 3, "description": "You emulate the ideal of Azi Dahaka within and without, to levels visceral and abstract. Your psyche flows with the permutable nature of change. Like the protean Dracon, you are a whirlwind of temperaments. At the start of each story, you may choose one Personality Archetype to function as your Nature, spending the rest of the story perceiving the world through that perspective."},
        "Haven Affinity": {"cost": 3, "description": "You are the land. The land is you. The home soil calls to you. You give to it, and it gives to you. Your connection to the earth of your prime haven grants you an extra die to all dice pools when operating there. It also acts as a mystic beacon, allowing you to home in on its location with a standard Perception + Survival roll (difficulty 6)."},
        "Revenant Disciplines": {"cost": 3, "description": "The blood of your revenant family runs deep, deeper than the Embrace. The Disciplines that were innate to you as a ghoul have remained so as a Cainite. At character creation, select the ghoul family from which you hail. Instead of the Tzimisce's standard complement of Animalism, Auspex, and Vicissitude, you draw from your three family Disciplines for your starting allocation."},
        "Promethean Clay": {"cost": 5, "description": "Your flesh ripples and molds itself to your preternatural will, almost before you consciously invoke the change. The difficulty to use any Vicissitude power on yourself is two less than normal, and you may activate Vicissitude powers reflexively at your full dice pool while taking other actions. Only characters with at least one dot of Vicissitude may purchase this Merit."},
        # Ventrue
        "Connoisseur": {"cost": 2, "description": "Your study of the Auspex Discipline, combined with your rarified tastes, allows you powerful insights into the character of any whose blood you taste. The character tastes another's blood (potentially risking blood bond), and player rolls Perception + Empathy (difficulty 6 for mortals or 8 for Kindred). Vampires that do not have Auspex •• cannot take this Merit."},
        "Blessed by St. Gustav": {"cost": 4, "description": "Many Ventrue antitribu replace their traditional affinity for Presence with an aptitude for Auspex by means of the ignobilis ritus known as the Prayer to St. Gustav. For your piety and devotion to the Sabbat cause, you have been especially blessed and have an affinity for both Disciplines. This Merit is identical to Additional Discipline Merit, except that it can only be used to add Auspex as a fourth in-Clan discipline. Only Ventrue antitribu can take this Merit."},
        # Caitiff
        "Personal Masquerade": {"cost": 3, "description": "Thorough charm, manipulation, or just plain luck, you have managed to convince other vampires that you are a member of one of the Clans. Any social interactions with vampires ignorant of your true nature ignore your usual penalty for being Caitiff. However, you must constantly be vigilant of your ruse. Should anyone come to realize you have been playing them for fools, their vengeance will be swift."}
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
    },
    "Clan-Specific": {
        # Assamite
        "Outcast": {"bonus": 2, "description": "You have rejected the ethos of the caste into which you were Embraced. Perhaps you are one of the few viziers or sorcerers to support the Web of Knives or pursue the Path of Blood. Perhaps you made some kind of public spectacle that revealed your disdain for your fellow caste members. Your sire now rejects you, as do the other members of your caste. The difficulty of all Social rolls against members of your caste is at +2."},
        "Broken Antitribu": {"bonus": 3, "description": "You are one of those most pitiful things — an Assamite antitribu who still labors under the Tremere Curse. You have pledged yourself to the Sabbat, but you cannot perform diablerie and can only partake of Kindred vitae already transubstantiated through the Vaulderie. As a result, the difficulty of all Social rolls against other Sabbat members is at +2."},
        "Multiple Curses": {"bonus": 3, "description": "In addition to the normal curse imposed upon you by your caste or sect, you suffer one additional one associated with the Assamite Clan. Most likely, you are a rare vizier or sorcerer within the Sabbat who suffers the Baali Curse in addition to your normal caste-imposed curse, but at the Storyteller's discretion, other combinations may be possible."},
        # Brujah
        "Obvious Predator": {"bonus": 2, "description": "Your innate Brujah rage always percolates below the surface no matter how hard you try to project an image of calm. Mortals find you intrinsically menacing, and instinctively fear you for the violence you promise to unleash. The difficulty of all Social rolls made against mortals other than Intimidation rolls increases by 2."},
        # Followers of Set
        "Scales": {"bonus": 1, "description": "Set blessed you upon your Embrace, and you bear his mark. A portion of your skin is covered in scales. As a one-point Flaw, a small, easily hidden area of skin is covered. As a two-point Flaw, a whole limb is covered, while having a scaled, lipless face is a three-point Flaw. Kine are frightened and disturbed by the obviously unnatural scales, and Kindred have their own prejudices against the Setites. All social rolls receive a +2 difficulty when the scales are visible. This penalty does not apply to social interactions with other Setites. (1-3pt Flaw)"},
        "Venomous Bite": {"bonus": 2, "description": "You have developed venom glands in the roof of your mouth. The venom is a virulent neurotoxin, fatal to mortals, although Kindred and other supernatural creatures are unaffected by it. You, of course, are immune. The problem is you have no control over your poison glands. When you bite, you always inject this venom, usually killing your human victims. You must learn to feed in other ways, perhaps drawing the blood you need with a syringe or razor, if you do not wish to kill every time you feed."},
        "Forked Tongue": {"bonus": 2, "description": "Your tongue is forked, flickering, and inhumanly reptilian. Upholding the Masquerade becomes difficult for you. Note that this tongue does not inflict aggravated damage, nor draw blood."},
        "Heartless": {"bonus": 4, "description": "You have lost your heart. Either you removed it via The Heart of Darkness, or an elder did it to you, but either way you no longer have easy access to it. The heart might be in the possession of a foe, or simply missing. If it turns out that a Cainite possesses the heart (say a Setite elder, or your sire) you must obey their every command. If it's merely missing, the anxiety and obsession to find it interferes with your nightly existence, and may increase the difficulty of Willpower rolls by +1 at Storyteller discretion."},
        "Aura of the Typhon": {"bonus": 5, "description": "Something slithers beneath your skin, coiled in your very essence — something that causes the Lupines to stalk you for some dread purpose you do not understand. Their howls follow in your wake. You catch glimpses of blurred motion and the gleam of eyes and teeth in the dark. They get closer every night. What do they want from you?"},
        # Gangrel
        "Member of the Pack": {"bonus": 2, "description": "You can only summon, speak to, and command a specific type of animal — ravens, rats, and so forth — with Animalism. Your Storyteller is the best adjudicator of what types of animal are appropriate for this Flaw, but the choice should be fairly limiting. Other animals do not respond to your uses of Animalism at all."},
        "Rat in a Cage": {"bonus": 2, "description": "Anytime you are penned in or physically restrained (such as by a cage, or with handcuffs), you suffer acute anxiety. The difficulties of any rolls made under such circumstances are increased by two."},
        # Giovanni
        "Inbred": {"bonus": 1, "description": "Inbreeding, a common occurrence among the incestuous Giovanni Clan, can take many forms. The Inbred Flaw covers all manner of physical, mental, and emotional defects. A one-point Inbreeding is something simple and unobtrusive, such as eyes too close together or an underbite (+1 difficulty on Appearance rolls). A three-point Inbreeding is more severe: a congenital health condition (for mortals) or a crippling physical deformity (+2 difficulty on appropriate Strength, Dexterity, or Stamina rolls). (1-5pt Flaw)"},
        "Shadow Walker": {"bonus": 6, "description": "You are haunted by a wraith that follows you everywhere. This wraith is not under your control and may act against you or your interests. The wraith can manifest physically and interact with the world, though it cannot directly harm you. However, it can cause problems by revealing your secrets, sabotaging your plans, or attracting unwanted attention."},
        # Lasombra
        "Uncontrollable Night Sight": {"bonus": 2, "description": "Your night vision is good, but you can't turn it off. While you can see easily into the deepest shadows, any light is almost blinding to you. You suffer penalties the brighter the area you are in is lit, inversely proportional to the standard penalties for darkness. Even just standing in a well-lit room is uncomfortable to you."},
        "Insubordinate": {"bonus": 3, "description": "You like to be in charge so much you have a hard time following anyone else's orders. When given a plan or told to do something, you tend to do the opposite on principle. Whenever you are ordered to do something, you must make a Willpower roll with a difficulty depending on the importance of the superior and the danger of the task (difficulty 7 is typical). If you fail, you will do anything except what you've been told to do."},
        "Unproven": {"bonus": 3, "description": "Somehow, you have failed to prove yourself worthy of the name Lasombra. Maybe your sire did not test you well enough, or an opportunity to prove yourself has not come up. Whatever the reason, you are not truly considered part of the Clan. All social dealings with other Lasombra suffer a -3 dice penalty. You may also not be chosen to sit in judgment in the Courts of Blood."},
        # Malkavian
        "Paper Trail": {"bonus": 2, "description": "You've spent some time in state institutions like prisons or asylums, likely before your Embrace. Most people have some sort of information that relays date of birth and other bits of fact. This information is hard to eliminate, and may endanger the Masquerade. Enemies with the right influence may be able to track down the information and use it against you."},
        "Stigmata": {"bonus": 2, "description": "Oracles are often marked as messengers of the gods. Your markings come in the forms of phantom wounds that seep blood. The bleeding is slight but incessant, costing you an extra blood point every day just before you wake at dusk. The 2-point version means wounds that can be easily hidden from prying eyes, such as on the hands or the side. You gain a +1 difficulty to all Social rolls when dealing with someone aware of your condition. The 4-point version can't be easily hidden, like bleeding eyes. The Social penalty increases to +2, and one of your Attributes also gains a +1 difficulty to all rolls because of the constant seeping blood. (2 or 4pt Flaw)"},
        "Infectious": {"bonus": 3, "description": "Madness flows within your blood, but your bite carries a taint as well. Mortals take a temporary derangement for every three points of blood you take from them. The derangements stay until the mortal restores the lost blood."},
        "Overstimulated": {"bonus": 3, "description": "Malkavians notice things that many others do not. That means keeping their eyes and ears open far longer than anyone else does. That makes you easily distracted when trying to focus. Take a +2 penalty to all rolls involving Perception."},
        "Dead Inside": {"bonus": 4, "description": "You feel nothing but pain and numbness. While others find ways to make their lives worth living, you sometimes don't get that thrill. Once per session, the Storyteller may cancel any gain of Willpower you made by playing to your Nature or Demeanor."},
        # Nosferatu
        "Stench": {"bonus": 1, "description": "Most Nosferatu pick up a certain odor, but you stink so bad even your Clan-mates find you hard to be close to. Your presence is preceded by your stench, removing two die from all Stealth rolls."},
        "Dangerous Secret": {"bonus": 1, "description": "You have come to know something you really wish you hadn't discovered. Worse yet, the people you have the subjects of the secret more enthusiastic about getting rid of you. You may even be implicated in the secret and risk going down with them. The more potent the Flaw, the more powerful the people in question are, and the more they want it silenced. (1-5pt Flaw)"},
        "Anosmia": {"bonus": 2, "description": "Your life in the sewer has removed your sense of smell and taste. This means you are unperturbed by even the worst stench or most disgusting flavor. However, it also means you cannot ever succeed at any Perception rolls that rely of taste or smell. It also does not make you immune in any way to gas attacks or poisons; you just won't be able to tell they are there."},
        "Parasitic Infestation": {"bonus": 2, "description": "Living in the dark has made you a home to all manner of creepy crawlies and bloodsuckers. Your skin is crawling with ticks, lice, and leeches of all descriptions. They constantly bite and burrow, and having fed on your vitae, they have become very hard to kill. Not only can you not command them, you have tried everything to get rid of them and still they persist. Whatever the reason, they find you so succulent they reduce your blood pool by the result of a die roll each night."},
        "Bestial": {"bonus": 3, "description": "You have taken on more animalistic features than most Nosferatu. Perhaps you have fur, or claws, or a tail. These features make you even more monstrous than your Clan-mates, and you suffer additional social penalties. The difficulty of all Social rolls is increased by +1, and you may have difficulty fitting into normal clothing or spaces."},
        "Enemy Brood": {"bonus": 3, "description": "You have made enemies of another Nosferatu brood or family. They will go out of their way to make your unlife difficult, spreading rumors, sabotaging your plans, and generally making trouble for you whenever possible."},
        "Putrescent": {"bonus": 4, "description": "Your body is in a constant state of decay. You look and smell like a rotting corpse, and your appearance is even more disturbing than that of most Nosferatu. The difficulty of all Social rolls is increased by +2, and you may have difficulty maintaining the Masquerade."},
        "Contagious": {"bonus": 5, "description": "Your very presence spreads disease. Mortals who come into contact with you may become ill, and you may inadvertently spread plagues wherever you go. This makes it extremely difficult to maintain the Masquerade, and you may find yourself hunted by mortals who have connected you to outbreaks of disease."},
        # Ravnos
        "Chandala": {"bonus": 1, "description": "Being a member of the lowest jati, the Chandala, is a mixed bag. You are responsible for the disposal of corpses, as well as many other foul tasks, but at the same time, you are often ignored. Your Social rolls against other Ravnos are made at a +2 difficulty. You do not have to take this Flaw to be a member of the Chandala jati, but only members of the Chandala jati may have this Flaw."},
        "Flawed Reality": {"bonus": 2, "description": "Your illusions always contain a notable flaw, and as such, are easier to disbelieve. The difficulties of all rolls to disbelieve your illusions are reduced by two."},
        "Oathbreaker": {"bonus": 2, "description": "Making an oath ties one person's svadharma to another, linking the two spirits until the oath can be fulfilled. With this in mind, a Ravnos never breaks her word once given in good faith, and so long as it was done with proper ceremony. If the Ravnos spits into her palm and shakes on her word, then the oath cannot be broken without negatively impacting the vampire's svadharma. The oathbreaker will lose her way, falling into vice and worthlessness, until the broken oath can be redeemed. Anyone who looks at your aura can see a sickly red slash indicating the broken oath. You may not spend Willpower points."},
        "Lost Svadharma": {"bonus": 3, "description": "You have lost your way, your purpose, your svadharma. Without this guiding principle, you are adrift in the world, unable to find meaning or direction. The difficulty of all Willpower rolls is increased by +1, and you may find it difficult to maintain your sense of self."},
        # Toreador
        "Tortured Artist": {"bonus": 1, "description": "Nothing is ever good enough for your work. No matter how much praise is lavished upon you, you can only see the flaws and mistakes. This leads to long periods of ennui, which makes your artistic work irregular at best. Further, you throw yourself into business arrangements and social situations with intensity, which often leads to heartbreak, which leads to the pain and passion that fuels your next work. You are at +1 difficulty on Social rolls in which you are being praised, complimented, or treated with respect."},
        "Private Life": {"bonus": 3, "description": "You have a completely separate life that no other Kindred know about. It may be your mortal family that you have turned into ghouls, or a YouTube channel that you use to talk in metaphor about your frustrations with Kindred society. If discovered, this could risk other vampires accusing you of breaching the Masquerade (if Camarilla), consorting with humanity instead of being a superior vampire (if Sabbat), or just overall paranoia and suspicion on why you're keeping such deep secrets."},
        # Tremere
        "Arcane Curse": {"bonus": 1, "description": "Because of either your studies or someone else's, you suffer from a magical curse. It might be an aversion or allergy, or even a strange magical effect. The level of the flaw depends on how debilitating the curse is. Curing the affliction may be impossible, or require some sort of quest or advanced research. (1-5pt Flaw)"},
        "Cloistered": {"bonus": 2, "description": "You have spent almost all of your undead existence in the halls of the chantry, making Kindred society rather new and confusing for you. You suffer a -2 dice penalty to any social interactions with those outside the Tremere."},
        "Betrayer's Mark": {"bonus": 3, "description": "Even though you are loyal to House and Clan Tremere, for some reason you are branded with the mark of the antitribu. It might be that you have returned to the Clan after leaving the Sabbat or that you unwittingly or as part of an undercover operation took part in the Vaulderie. Whatever the reason, the mark makes other Tremere wary of you. You will have to go that extra mile to prove yourself, and few among the Clan will trust you with positions of power and responsibility."},
        "Bound to the Clan": {"bonus": 3, "description": "You have done more than just drink from the blood of the elders. Whether as punishment or by choice, you have become fully blood bound to Clan Tremere. You cannot act against the Clan, and find everything you do works in the service of the Tremere. You might not like it, but you can't help yourself doing it. Of course, now you are bound to the Clan, you cannot be bound to another individual."},
        "Mage Blood": {"bonus": 5, "description": "Your blood is so tied to magic that you find you are unable to use any Discipline apart from Thaumaturgy (and for Kindred who are not Tremere, it is still paid for at out-of-Clan rates). While no path or ritual is barred to you, you may not gain any dots in any other Discipline."},
        "Thaumaturgically Inept": {"bonus": 5, "description": "Something about you refuses to respond to Thaumaturgy. Magic just doesn't work for you. You cannot take any ability in the Thaumaturgy Discipline or any of its paths or rituals. For a Tremere this is doubly difficult, as skill in Thaumaturgy is often the key to position within the Clan. Only Tremere can take this Flaw."},
        # Tzimisce
        "Unblinking": {"bonus": 1, "description": "Your eyes do not close. Ever. Perhaps you have left your humanity too far behind to upkeep such habits, or perhaps you fleshcrafted some form of transparent eye-scale or nictitating membrane. Your quirk probably makes astute observers uncomfortable, adding +1 to the difficulty of friendly social interactions with humans, Kindred on Humanity, and others with mortal sensibilities."},
        "Ancestral Soil Dependence": {"bonus": 2, "description": "Your flesh yearns for a homeland you have never seen. The voice of Kupala punishes your day sleep if this yearning is not met. The soil from a place important to you as a mortal will not suffice; in addition, you require two handfuls of the tainted Eastern European soil of the ancestral Tzimisce homeland. Characters Embraced in Eastern Europe can't take this Flaw (they're already dependent on the local soil)."},
        "Faceless": {"bonus": 3, "description": "You have escaped the tyranny of physical self-identity. Call no face your own. Every sunset, you awaken to a new visage, an amalgam pieced together from memory and dream. Your features, ethnicity, even gender become fluid things while you sleep. While this Flaw exemplifies the extreme ideals of Azi Dahaka (and should impress most Metamorphosists), it can make social interactions difficult."},
        "Privacy Obsession": {"bonus": 3, "description": "You are obsessed with privacy and secrecy. You cannot stand the thought of others knowing your business, and you go to extreme lengths to keep your affairs hidden. This makes it difficult to form relationships or work with others, and you may find yourself isolated and alone."},
        "Revenant Weakness": {"bonus": 3, "description": "You suffer from a weakness associated with your revenant heritage. This might be an allergy to a specific substance, a vulnerability to certain types of damage, or some other flaw that makes you less effective than other Tzimisce."},
        "Consumption": {"bonus": 5, "description": "You are consumed by an insatiable hunger that goes beyond the normal need for blood. You must constantly feed, and you may find yourself driven to extremes to satisfy your hunger. This makes it difficult to maintain the Masquerade, and you may find yourself hunted by mortals or other Kindred."},
        # Ventrue
        "Uncommon Vitae Preference": {"bonus": 2, "description": "Your preferred source for vitae is rarified even by the standards of your Clan, such as 'only Korean War vets,' 'only Federal Court Judges,' or 'only virgins over the age of 40.' The difficulty of all hunting rolls for your character is increased by +2, to a maximum of 9."},
        # Caitiff
        "Clan Weakness": {"bonus": 2, "description": "Despite your failure to adopt your original Clan's other abilities, you did inherit their weakness. While this can be deadly to the unprepared vampire, a canny Caitiff might turn this to their advantage to better blend among the parent Clan."},
        "Fangless": {"bonus": 2, "description": "Considered the mark of a true mongrel, you never developed your fangs, or you lacked teeth before the Embrace. Either way, you have to use a knife or otherwise drink from bleeding wounds. You have no natural way beyond Disciplines to inflict aggravated damage."},
        "Ignorance": {"bonus": 2, "description": "Many sires abandon their Caitiff progeny without a word of instruction or warning about their new nature. For most Princes, ignorance is no excuse for a breach of the Masquerade, and Sabbat packs are quick to notice weakness. The character starts with no knowledge of the abilities, customs, or politics of the undead, and must learn from their mistakes or find a mentor."},
        "Bulimia": {"bonus": 4, "description": "You hunger for blood, and like all vampires, you will eventually feed, but the thought of it still makes you sick. Maybe you're just not cut out for an eternity of bloodsucking, or you had an eating disorder in life that has followed you to the other side of mortality. Whatever the reason, you can't hold your blood. Whenever you feed, make a Stamina roll with a difficulty 8. If you fail, you vomit out the fresh blood before it can be absorbed into your body, spraying it everywhere."}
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

