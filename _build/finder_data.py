"""Game finder data for the home page (added 6 Dec 2026).

slug: (occasions, audiences, min players, max players)
occasions: xmas, nye, love, bday, hen, easter, any
audiences: kids, family, adults, work
"""

OCCASIONS = [("xmas", "Christmas"), ("nye", "New Year or Burns Night"), ("love", "Valentine's or date night"),
             ("bday", "A birthday or sleepover"), ("hen", "Hen, stag or shower"), ("easter", "Easter"), ("any", "Just a fun night in")]
AUDIENCES = [("kids", "Kids"), ("family", "Family, all ages"), ("adults", "Grown-ups"), ("work", "Work or a class")]
SIZES = [("2", "Just 2", 2, 2), ("small", "3 to 8", 3, 8), ("mid", "9 to 20", 9, 20), ("big", "20 or more", 21, 60)]

FINDER = {
    "ultimate-christmas-games-bundle": ("xmas", "family adults work", 4, 50),
    "christmas-party-games": ("xmas", "adults work family", 6, 30),
    "christmas-family-quiz": ("xmas", "family adults", 4, 40),
    "christmas-bingo": ("xmas", "kids family", 3, 30),
    "christmas-emoji-games": ("xmas", "family adults kids work", 2, 30),
    "christmas-escape-room": ("xmas", "kids family", 2, 8),
    "christmas-eve-box-kit": ("xmas", "kids", 1, 6),
    "secret-santa-kit": ("xmas", "work adults", 5, 40),
    "christmas-guess-the-price": ("xmas", "family adults work", 3, 30),
    "beat-the-minute-christmas-games": ("xmas", "family adults kids work", 4, 30),
    "gift-exchange-dice-game": ("xmas", "family adults work", 4, 20),
    "ugly-christmas-sweater-party-kit": ("xmas", "adults work", 8, 50),
    "christmas-cookie-exchange-kit": ("xmas", "adults family", 6, 20),
    "giant-christmas-word-search": ("xmas", "kids family", 1, 30),
    "christmas-scavenger-hunt": ("xmas", "kids", 1, 8),
    "kids-christmas-bundle": ("xmas", "kids", 1, 6),
    "office-christmas-party": ("xmas", "work", 8, 50),
    "classroom-christmas": ("xmas", "kids work", 10, 35),
    "christmas-dinner-table": ("xmas", "family adults", 4, 14),
    "new-years-eve-games": ("nye", "adults family", 4, 30),
    "nye-time-capsule": ("nye", "family kids adults", 2, 10),
    "burns-night-party-pack": ("nye", "adults family", 4, 30),
    "date-night-murder-mystery": ("love", "adults", 2, 2),
    "couples-game-bundle": ("love", "adults", 2, 2),
    "valentines-games": ("love", "adults", 2, 20),
    "kids-valentine-cards": ("love", "kids", 1, 35),
    "birthday-party-games": ("bday", "kids family adults", 4, 30),
    "kids-birthday-treasure-hunt": ("bday any", "kids", 1, 10),
    "sleepover-party-games": ("bday", "kids", 2, 8),
    "retirement-party-games": ("bday", "work adults", 6, 50),
    "hen-party-games": ("hen", "adults", 4, 20),
    "stag-do-games": ("hen", "adults", 4, 20),
    "bridal-shower-games": ("hen", "adults", 6, 30),
    "baby-shower-games": ("hen", "adults family", 6, 30),
    "kids-wedding-activity-pack": ("hen", "kids", 1, 20),
    "escape-room-kids": ("any bday", "kids family", 2, 8),
    "easter-egg-hunt": ("easter", "kids family", 1, 15),
    "winter-activity-pack-for-kids": ("any", "kids", 1, 4),
    "football-party-games": ("any bday", "adults family", 4, 30),
}
