"""Treasure hunt and scavenger hunt guides (added 6 Dec 2026).

Evergreen, year-round niche ("treasure hunt" ~135k searches/month worldwide, "treasure hunt clues" 2.4k-8k/month,
"easter hunt clues" peaks ~12k in April). Guides only (no new products, per Jim 6 Dec): each links to the hunt packs already in the Etsy shop.
"""
from guides_xmas import pack, sec, ul, ol
from hunts_data import (HOUSE_CLUES, EASTER_INDOOR, EASTER_GARDEN, BIRTHDAY_KIDS, BIRTHDAY_ADULTS,
                        HARD_RIDDLES, INDOOR_TODDLER, INDOOR_5_8, INDOOR_9_12, NATURE)

DATE = "2026-12-06"


def clue_list(items):
    """items: (hiding place, clue)."""
    return "<ol class=\"clues\">" + "".join(f"<li>“{c}”<br><span class=\"ans\">Hide it: {p}</span></li>" for p, c in items) + "</ol>"


def ticks(key, items):
    """A tick-box list the reader can use during the hunt (state kept on their device by site.js)."""
    return (f'<div class="tick-prog"><span><b>0 of {len(items)}</b> found</span><span class="bar"><i></i></span><button type="button">Start again</button></div>'
            f'<ul class="tick" data-key="{key}">' + "".join(f'<li><label><input type="checkbox"><span>{i}</span></label></li>' for i in items) + "</ul>")


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div class="tbl-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


HUB_LINK = '<p>More ideas: see our <a href="/treasure-hunts/">treasure hunt and scavenger hunt hub</a>, with ideas for every age.</p>'

# ---------------------------------------------------------------- 1. Treasure hunt clues for kids
rooms = []
for room in ["Kitchen", "Living room", "Hall", "Bathroom", "Bedroom", "Anywhere"]:
    items = [(p, c) for r, p, c in HOUSE_CLUES if r == room]
    rooms.append(f'<h3 id="{room.lower().replace(" ", "-")}">{room} clues</h3>' + clue_list(items))

KIDS = dict(
    slug="treasure-hunt-clues-for-kids", cat="Treasure hunts", date=DATE, mins=8,
    title="30 treasure hunt clues for kids (rhyming, with answers)",
    seo_title="30 Treasure Hunt Clues for Kids: Rhyming, With Answers ",
    meta="30 rhyming treasure hunt clues for kids to hide around the house, sorted by room, with the hiding place for each one.",
    teaser="Rhyming clues for every room in the house, sorted by room.",
    image="kids-birthday-treasure-hunt-1.jpg",
    answer="A treasure hunt for kids is a trail of clues. Each clue is a little rhyme that describes a place in the house, and that's where the next clue is hidden. The last clue leads to the treasure. Pick 8 to 12 clues from the 30 below for a hunt that lasts 15 to 25 minutes, ideal for ages 4 to 10.",
    html="<p>A treasure hunt costs nothing, works on a rainy afternoon and keeps children busy for longer than you'd expect. The clues below are short rhymes that a 6-year-old can read and a 4-year-old can solve with help. They're sorted by room, so you can build a trail that zig-zags round the house.</p>"
         + sec("clues", "30 rhyming treasure hunt clues", "<p>Each clue describes the place where you hide the <em>next</em> clue. The hiding place is in grey, for the grown-up.</p>" + "".join(rooms))
         + pack("kids-birthday-treasure-hunt-1.jpg", "Kids Birthday Treasure Hunt", "Picture clues for ages 4 to 7 (no reading needed), riddles for 8 to 12, hiding maps and a certificate.", "4612032911", "kids-birthday-treasure-hunt")
         + sec("setup", "How to set up a treasure hunt in 10 minutes", ol([
             "<b>Choose the treasure.</b> Sweets, a small toy, a film night voucher or the birthday present.",
             "<b>Pick 8 to 12 clues</b> and put them in order. Write the order on the grown-up sheet.",
             "<b>Hide them backwards.</b> Start at the treasure and work back to clue 1. That way nothing gets missed.",
             "<b>Hand over clue 1</b> to start the hunt. Every other clue goes in the place the clue before it describes.",
             "<b>Stay close</b> for the first two clues so everyone gets the idea, then let them run."]))
         + sec("ages", "Treasure hunts by age", table(["Age", "Clues", "What works"], [
             ["3 to 5", "5 to 6", "A grown-up reads each clue. Use rooms they know well, and big, obvious hiding places."],
             ["6 to 8", "8 to 10", "Rhyming clues they can read alone. Add one tricky clue near the end."],
             ["9 to 12", "10 to 12", "Riddles, codes and anagrams. Try our <a href=\"/ideas/treasure-hunt-riddles-for-teens-and-adults/\">hard treasure hunt riddles</a>."],
             ["Mixed ages", "10", "Pair an older reader with a younger runner. Give each team a different colour of card."]]))
         + sec("write", "How to write your own treasure hunt clues", "<p>Use this simple pattern: <b>what the place does</b> + <b>where to look</b>. For example, the washing machine \"swallows your socks\", so the clue says \"I spin and I splash and I swallow your socks\". Then add a rhyme for where to look. Personal clues work brilliantly: \"Where Grandad falls asleep after lunch\" is easy to solve and makes everyone laugh.</p>")
         + sec("treasure", "Treasure ideas that aren't sweets", ul([
             "A voucher for choosing tonight's film or tea",
             "A new book, with a bookmark that says \"You found it!\"",
             "Craft bits for an afternoon project",
             "An IOU for a trip to the park, swimming or the cinema",
             "A homemade certificate: Official Treasure Hunter"]))
         + HUB_LINK,
    toc=[("clues", "30 clues"), ("setup", "How to set it up"), ("ages", "By age"), ("write", "Write your own"), ("treasure", "Treasure ideas")],
    faq=[("How many clues should a treasure hunt have?", "8 to 12 clues takes 15 to 25 minutes for most children. Use 5 or 6 for under-fives and up to 12 for ages 9 and up."),
         ("How do you hide treasure hunt clues?", "Start at the treasure and work backwards to clue 1. Each clue goes in the place the clue before it describes, and clue 1 is handed to the children to start."),
         ("What age is a treasure hunt for?", "Rhyming clue hunts suit ages 4 to 10. Under-fives can play with a grown-up reading the clues, and older children enjoy riddles and codes."),
         ("Is there a printable treasure hunt?", "Yes. Our Kids Birthday Treasure Hunt pack has picture clues for ages 4 to 7, riddles for 8 to 12, hiding maps and a certificate, in A4 and US Letter.")],
)

# ---------------------------------------------------------------- 2. Easter egg hunt clues
EASTER = dict(
    slug="easter-egg-hunt-clues", cat="Easter", date=DATE, mins=7,
    title="24 Easter egg hunt clues and riddles (indoor and garden)",
    seo_title="24 Easter Egg Hunt Clues & Riddles: Indoor and Garden ",
    meta="24 rhyming Easter egg hunt clues: 12 for indoors and 12 for the garden, each with its hiding place. Plus tips for running a hunt with mixed ages.",
    teaser="12 indoor and 12 garden clues, each with its hiding place.",
    image="easter-egg-hunt-1.jpg",
    answer="An Easter egg hunt with clues turns a quick hunt into a trail: each rhyming clue leads to a hiding place with an egg and the next clue. Below are 12 indoor clues and 12 garden clues with answers. Easter Sunday 2027 is 28 March, so you can print them now and be ready.",
    html="<p>A clue trail makes an Easter egg hunt last longer and stops the fastest child grabbing everything in two minutes. Use the indoor clues if it rains (it's a British Easter, so it might), or mix indoor and garden for a longer hunt.</p>"
         + sec("indoor", "12 indoor Easter egg hunt clues", clue_list(EASTER_INDOOR))
         + sec("garden", "12 garden Easter egg hunt clues", clue_list(EASTER_GARDEN))
         + pack("easter-egg-hunt-1.jpg", "Easter Egg Hunt Clues", "Four illustrated trails: indoor and garden, simple rhymes for ages 3 to 6 and proper riddles for 7 to 11.", "4602851883", "easter-egg-hunt")
         + sec("fair", "How to keep the hunt fair with mixed ages", ul([
             "<b>Give each child a colour.</b> Wrap eggs in coloured foil or add a coloured sticker, and each child only collects their colour.",
             "<b>Set a limit.</b> \"Five eggs each\", then everyone helps the others find the rest.",
             "<b>Hide by height.</b> Low and obvious for toddlers, high and sneaky for older children.",
             "<b>Head start.</b> Under-fives get a one-minute head start."]))
         + sec("tips", "Easter egg hunt tips", ul([
             "<b>Count the eggs</b> as you hide them and write the number down. Chocolate is poisonous to dogs, so make sure none are left in the garden.",
             "<b>Keep chocolate out of the sun.</b> Hide garden eggs in the shade, or use plastic eggs with a token inside to swap for chocolate later.",
             "<b>Take a photo</b> of each hiding place so you can find the last stubborn egg.",
             "<b>Don't hide near ponds</b>, roads, the barbecue or anything sharp."]))
         + sec("timing", "When to do the hunt", "<p>Easter Sunday 2027 is <b>28 March</b>, and Good Friday is 26 March. Most families hunt on Sunday morning before lunch. If you're visiting family, take the printed clues with you: the indoor set works in any house.</p>")
         + HUB_LINK,
    toc=[("indoor", "12 indoor clues"), ("garden", "12 garden clues"), ("fair", "Mixed ages"), ("tips", "Tips"), ("timing", "When to do it")],
    faq=[("How many eggs should you hide per child?", "About 6 to 10 small eggs each is plenty. With clues, one egg at each clue spot works well."),
         ("When is Easter 2027?", "Easter Sunday 2027 is 28 March. Good Friday is 26 March and Easter Monday is 29 March."),
         ("How do you make an Easter egg hunt harder for older kids?", "Use riddles instead of rhymes, hide eggs higher and in sneakier places, or give them a code to crack before the last clue."),
         ("Is chocolate safe to leave in the garden?", "Not for long. Chocolate melts in the sun and is poisonous to dogs, so count the eggs and collect any that are left.")],
)

# ---------------------------------------------------------------- 3. Indoor scavenger hunt for kids
INDOOR = dict(
    slug="indoor-scavenger-hunt-for-kids", cat="Scavenger hunts", date=DATE, mins=6,
    title="Indoor scavenger hunt for kids: 47 things to find (by age)",
    seo_title="Indoor Scavenger Hunt for Kids: 47 Things to Find by Age ",
    meta="An indoor scavenger hunt list for kids, sorted by age: 12 things for toddlers, 20 for ages 5 to 8 and 15 harder finds for ages 9 to 12. Plus rules that stop arguments.",
    teaser="Ready-made lists for toddlers, 5 to 8s and 9 to 12s. Ready to use.",
    image="escape-room-kids-1.jpg",
    answer="An indoor scavenger hunt is a list of things for children to find around the house. Give each child a printed list and a bag or basket, set a timer for 15 or 20 minutes, and see who ticks off the most. Below are three lists by age: toddlers, ages 5 to 8 and ages 9 to 12.",
    html="<p>A scavenger hunt is different from a treasure hunt: there are no clues to follow, just a list of things to find. That makes it easier to set up (there's nothing to hide) and perfect for a rainy day, a playdate or the bit of a party where everyone needs to burn off energy.</p>"
         + sec("toddlers", "Toddlers and pre-school (ages 2 to 4)", "<p>Keep it to colours, shapes and familiar things, and hunt together.</p>" + ticks("indoor-toddler", INDOOR_TODDLER))
         + sec("five", "Ages 5 to 8: 20 things to find", ticks("indoor-5-8", INDOOR_5_8))
         + sec("nine", "Ages 9 to 12: 15 harder finds", "<p>Older children like a challenge. Let them use a phone or tablet to photograph finds instead of carrying them.</p>" + ticks("indoor-9-12", INDOOR_9_12))
         + sec("themes", "5 more indoor hunt ideas", ul([
             "<b>A to Z hunt:</b> find one thing for every letter of the alphabet. Q, X and Z are the hard ones.",
             "<b>Colour hunt:</b> find something in every colour of the rainbow and line them up in order.",
             "<b>Shape hunt:</b> a circle, a square, a triangle, a rectangle, a star and a heart.",
             "<b>Senses hunt:</b> something soft, something smelly, something noisy, something cold, something bumpy.",
             "<b>Photo hunt:</b> for older children. Take a photo of the oldest thing, the smallest thing and the funniest thing in the house."]))
         + pack("escape-room-kids-1.jpg", "Escape Room for Kids & Family", "The next step up from a scavenger hunt: puzzles, codes and a mystery to solve at home.", "4610756508", "escape-room-kids")
         + sec("rules", "Rules that stop arguments", ol([
             "Agree which rooms are off limits before you start.",
             "Everything goes back where it came from at the end.",
             "Set a timer and stop when it rings, even if the list isn't finished.",
             "For a mixed-age group, play in pairs so younger children don't get left behind."]))
         + HUB_LINK,
    toc=[("toddlers", "Toddlers"), ("five", "Ages 5 to 8"), ("nine", "Ages 9 to 12"), ("themes", "More ideas"), ("rules", "Rules")],
    faq=[("What is the difference between a scavenger hunt and a treasure hunt?", "A scavenger hunt is a list of things to find. A treasure hunt is a trail of clues that leads to a hidden treasure."),
         ("How long does an indoor scavenger hunt take?", "15 to 20 minutes is about right for most lists. Set a timer to keep it exciting."),
         ("What do you need for an indoor scavenger hunt?", "Just a printed list, a pencil and a bag or basket for each child. Older children can take photos instead."),
         ("What comes after a scavenger hunt?", "A printable escape room is a great next step: puzzles and codes to crack together at home. Older children love it.")],
)

# ---------------------------------------------------------------- 4. Nature scavenger hunt (UK seasons)
NATURE_HTML = "".join(sec(s.lower(), f"{s} nature scavenger hunt", ticks("nature-" + s.lower(), items)) for s, items in NATURE.items())
NATURE_G = dict(
    slug="nature-scavenger-hunt", cat="Outdoors", date=DATE, mins=6,
    title="Nature scavenger hunt for kids: 4 lists for every season",
    seo_title="Nature Scavenger Hunt for Kids: Spring, Summer, Autumn & Winter Lists ",
    meta="Nature scavenger hunt lists for kids for spring, summer, autumn and winter, with 15 things to spot in each season in UK parks, gardens and woods. Plus how to keep it safe.",
    teaser="15 things to spot in each season, for parks, gardens and woods.",
    image="winter-activity-pack-for-kids-1.jpg",
    answer="A nature scavenger hunt is a list of plants, animals and natural things for children to spot on a walk. The best lists change with the season, so below there are four: spring, summer, autumn and winter, each with 15 things you can find in a UK park, garden or wood. Tick them off instead of picking them.",
    html="<p>A nature hunt turns \"are we nearly there?\" into \"I found one!\". These lists are written for British parks and woods, with things children can really find in each season. Print the one for this time of year, take a pencil and see how many you can tick.</p>"
         + NATURE_HTML
         + sec("code", "Look, don't pick", "<p>Teach children the simple version of the <b>Countryside Code</b>: look and leave things where they are. A few things to know:</p>" + ul([
             "<b>Wild bluebells</b> are protected in the UK, so never pick them.",
             "<b>Mushrooms and toadstools</b> can be poisonous. Look, photograph, don't touch.",
             "<b>Frogspawn and nests</b> should be watched from a distance.",
             "Fallen conkers, acorns, pine cones and leaves are fine to collect.",
             "Wash hands after the hunt, before snacks."]))
         + sec("extras", "Make it last longer", ul([
             "Bring a cheap magnifying glass. Bark, moss and bugs look amazing up close.",
             "Do bark or leaf rubbings with crayons on the back of the sheet.",
             "Take the same walk each season and compare what's changed.",
             "Give a point for each find and a bonus point for things nobody else spotted."]))
         + pack("winter-activity-pack-for-kids-1.jpg", "Winter Activity Pack for Kids", "25 pages of colouring, mazes and puzzles for cold days, ages 4 to 9.", "4612050362", "winter-activity-pack-for-kids")
         + HUB_LINK,
    toc=[("spring", "Spring"), ("summer", "Summer"), ("autumn", "Autumn"), ("winter", "Winter"), ("code", "Look, don't pick"), ("extras", "Make it last longer")],
    faq=[("What should be on a nature scavenger hunt list?", "Things children can really find this season: leaves, flowers, bugs, birds and seeds. In winter that's holly, robins, frost and footprints. In autumn it's conkers, acorns and coloured leaves."),
         ("What age is a nature scavenger hunt for?", "Ages 3 to 11. Younger children can match pictures or colours, older ones can try to name what they find."),
         ("Can you do a nature scavenger hunt in winter?", "Yes. Look for holly, ivy, robins, frost, footprints in mud, bare trees and evergreen trees. The winter list above has 15 ideas."),
         ("Is it OK to pick things on a nature hunt?", "Fallen leaves, conkers, acorns and pine cones are fine. Leave wild flowers, especially bluebells, mushrooms, nests and frogspawn where they are.")],
)

# ---------------------------------------------------------------- 5. Birthday treasure hunt clues
BIRTHDAY = dict(
    slug="birthday-treasure-hunt-clues", cat="Treasure hunts", date=DATE, mins=6,
    title="Birthday treasure hunt clues that lead to the present",
    seo_title="Birthday Treasure Hunt Clues: 20 Rhymes That Lead to the Present (Kids & Adults)",
    meta="20 birthday treasure hunt clues that lead to the present: 10 for kids and 10 for adults or a partner, each with its hiding place.",
    teaser="10 clues for kids and 10 for a partner, ending at the present.",
    image="kids-birthday-treasure-hunt-2.jpg",
    answer="A birthday treasure hunt hides the present at the end of a trail of clues. The birthday person gets clue 1 with their card, and each clue leads to the next until they find the gift. Below are 10 clues for children and 10 for adults or a partner, each in order, with the hiding place.",
    html="<p>Hunting for a present is half the fun of getting it. These two trails are written in order, so you can print them, hide them and go. The children's trail ends under the stairs, and the grown-up one ends in the wardrobe, but you can swap the last hiding place for wherever the present fits.</p>"
         + sec("kids", "10 birthday clues for kids (in order)", clue_list(BIRTHDAY_KIDS))
         + pack("kids-birthday-treasure-hunt-1.jpg", "Kids Birthday Treasure Hunt", "Picture clues for ages 4 to 7, riddles for 8 to 12, hiding maps, a treasure chest sign and a certificate.", "4612032911", "kids-birthday-treasure-hunt")
         + sec("adults", "10 birthday clues for adults or a partner (in order)", clue_list(BIRTHDAY_ADULTS))
         + sec("ideas", "Ways to make it special", ul([
             "<b>One clue per year.</b> For a 7th birthday, hide 7 clues. For a 40th, maybe stick to 10.",
             "<b>A small gift at each stop.</b> Sweets for kids, or a mini bottle, a photo or a memory for a partner.",
             "<b>Memory clues.</b> \"Where we had our first takeaway\" or \"the place you always lose your keys\".",
             "<b>Party game.</b> At a party, split the guests into teams with different coloured clues and the same treasure.",
             "<b>Morning surprise.</b> Put clue 1 on the breakfast tray or inside the birthday card."]))
         + sec("party", "Using a treasure hunt at a kids' party", "<p>Run the hunt after food, when everyone needs to move. With more than 6 children, make two teams with different coloured clue cards that lead to the same treasure box, and fill it with party bags so everyone wins. Want more games for the day? See our <a href=\"/p/birthday-party-games/\">Birthday Party Games Bundle</a>.</p>")
         + HUB_LINK,
    toc=[("kids", "10 clues for kids"), ("adults", "10 clues for adults"), ("ideas", "Make it special"), ("party", "At a party")],
    faq=[("How do I start a birthday treasure hunt?", "Put clue 1 inside the birthday card or on the breakfast tray. Hide the others backwards, starting at the present."),
         ("How many clues for a birthday treasure hunt?", "6 to 10 clues is ideal. Some families hide one clue for each year of the child's age."),
         ("Can adults do a birthday treasure hunt?", "Yes, and it's a lovely surprise for a partner. Use personal, funny clues and add a small treat at each stop."),
         ("Where should I hide the birthday present?", "Somewhere big enough and out of the way: the cupboard under the stairs, the wardrobe, the car boot or the shed.")],
)

# ---------------------------------------------------------------- 6. Hard treasure hunt riddles
HARD = dict(
    slug="treasure-hunt-riddles-for-teens-and-adults", cat="Treasure hunts", date=DATE, mins=6,
    title="22 hard treasure hunt riddles for teens and adults (with answers)",
    seo_title="22 Hard Treasure Hunt Riddles for Teens & Adults, With Answers ",
    meta="22 hard treasure hunt riddles for teens and adults: classic riddles, anagrams, number codes and a backwards clue, each with its answer and hiding place.",
    teaser="Riddles, anagrams and codes for older hunters, with answers.",
    image="escape-room-kids-2.jpg",
    answer="For teens and adults, use riddles and puzzles instead of rhymes: each clue's answer is the hiding place of the next one. Below are 16 classic riddles, 3 anagrams, 2 number codes and a backwards clue, all with answers. Mixing puzzle types keeps a hunt interesting for 20 to 40 minutes.",
    html="<p class=\"hint-hand\">Tap an answer to reveal it. No peeking!</p><p>Teenagers and grown-ups solve a rhyming clue in two seconds. Riddles slow things down and get people arguing in the best way. Use these for a teen birthday, a family Christmas, a hen do or a work team event. Each answer is a household object, so the next clue goes on or near it.</p>"
         + sec("riddles", "22 riddles, anagrams and codes", table(["#", "Type", "Clue", "Answer (hide it here)"],
             [[str(i + 1), t, c, f'<b class="rv">{a}</b>'] for i, (t, c, a) in enumerate(HARD_RIDDLES)]))
         + sec("mix", "How to build a great grown-up hunt", ol([
             "Mix the types: two riddles, then an anagram, then a code. Variety stops it feeling like homework.",
             "Put the hardest clue in the middle, not at the end, so people finish on a high.",
             "Allow one \"hint card\" per team. They can open it once if they're stuck.",
             "Teams of 2 to 4 work best. Bigger teams leave someone standing around.",
             "Time it. Fastest team to the treasure wins, with a bonus for not using the hint."]))
         + sec("codes", "Make your own code clues", ul([
             "<b>Number code:</b> write the word with A=1, B=2 and so on. SOFA is 19 15 6 1.",
             "<b>Anagram:</b> shuffle the letters into a silly phrase. FRIDGE becomes FIG RED.",
             "<b>Backwards:</b> write the clue in reverse. LOOK IN THE BOOT becomes TOOB EHT NI KOOL.",
             "<b>First letters:</b> write a sentence where the first letters spell the place. <em>Big Old Owls Kiss Sheep</em> spells BOOKS."]))
         + pack("escape-room-kids-1.jpg", "Escape Room for Kids & Family", "Want more puzzles? A printable escape room with codes, locks and a mystery to solve.", "4610756508", "escape-room-kids")
         + HUB_LINK,
    toc=[("riddles", "22 riddles"), ("mix", "Build a great hunt"), ("codes", "Make your own codes")],
    faq=[("What are good treasure hunt riddles for adults?", "Classic object riddles work well: \"I have keys but open no locks\" (a keyboard) or \"I get wetter the more I dry\" (a towel). Mix them with anagrams and number codes."),
         ("How do you make a treasure hunt harder?", "Use riddles instead of rhymes, add codes and anagrams, hide clues inside things rather than on them, and allow only one hint per team."),
         ("How long should an adult treasure hunt take?", "Around 20 to 40 minutes with 8 to 12 clues. Any longer and people start to drift off."),
         ("How do I stop teams getting stuck?", "Give each team one sealed hint card they can open once. It keeps everyone moving without giving the game away.")],
)

HUNT_GUIDES = [KIDS, EASTER, INDOOR, NATURE_G, BIRTHDAY, HARD]

HUB_FAQ = [
    ("What is the difference between a treasure hunt and a scavenger hunt?", "A treasure hunt is a trail of clues that leads to one hidden treasure. A scavenger hunt is a list of things to find, with no clues to follow."),
    ("How do you set up a treasure hunt?", "Choose the treasure, pick 8 to 12 clues, then hide them backwards, starting at the treasure. Hand clue 1 to the players to start."),
    ("What age are treasure hunts for?", "Any age. Rhyming clues suit ages 4 to 10, riddles and codes suit 10 and up, and grown-ups love a hard hunt at parties."),
    ("Do you sell printable treasure hunts?", "Yes. Our Etsy shop has illustrated Easter egg hunt clues, a kids birthday treasure hunt, a Christmas scavenger hunt and family escape rooms, all instant downloads in A4 and US Letter."),
]
