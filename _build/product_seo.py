"""Unique on-site copy for every product page.

The Etsy listing text (products.json "description") is shown lower down as the
"What's inside" list. Everything here is written for the website only, so the
pages are not copies of the Etsy listings.

Fields per slug:
  title   SEO title (keep under ~60 characters; " | Play & Plan Paper" is added if it fits)
  meta    meta description (under ~155 characters)
  answer  2-sentence quick answer shown under the H1 (what it is, who it's for)
  facts   list of (label, value) shown in the spec list
  best    "Perfect for" bullet list
  how     "How to use it" steps
  faq     product-specific (question, answer) pairs
  guides  related guide slugs (ideas/<slug>/)
"""

P = {}

# ---------------------------------------------------------------- CHRISTMAS
P["ultimate-christmas-games-bundle"] = dict(
    title="Ultimate Christmas Games Bundle: 30+ Printable Games",
    meta="Six printable Christmas packs in one download: party games, a 100-question quiz, bingo, a scavenger hunt, office games and dinner table games.",
    answer="Six of our Christmas packs in one download, with more than 30 games between them. It covers Christmas Day with the family, a grown-ups' party, the office do and the kids, so you only buy once.",
    facts=[("Games", "30+ across 6 packs"), ("Ages", "Kids to grandparents"), ("Group size", "Works for 4 to 30")],
    best=["A big family Christmas Day with mixed ages", "Hosting more than one party in December", "Office parties and quiz nights", "Anyone who would otherwise buy 3 or more packs"],
    how=["Download the A4 or US Letter ZIP and unzip it on a computer.", "Pick the packs you need for each event: quiz for the evening, bingo for the kids, table games for dinner.", "Print only those pages, at 100% / actual size.", "Keep the files and print again next year."],
    faq=[("What's in the Ultimate Christmas Games Bundle?", "Christmas Party Games (12 games), the Christmas Family Quiz, Christmas Bingo with 60 cards, the Christmas Scavenger Hunt, Office Christmas Party Games and the Christmas Dinner Table Pack."),
         ("Is the bundle cheaper than buying the packs separately?", "Yes. Buying the six packs as a bundle costs less than buying them one at a time."),
         ("Can I use it at work and at home?", "Yes. Print whatever you need for your own household, party or office event.")],
    guides=["christmas-games-for-large-groups", "printable-christmas-games-for-adults", "christmas-quiz-questions-and-answers"])

P["christmas-party-games"] = dict(
    title="12 Printable Christmas Party Games for Adults & Family",
    meta="12 printable Christmas party games: Would You Rather, Who's Most Likely To, charades, the Left Right game and more. Print tonight, answer keys included.",
    answer="Twelve no-fuss Christmas party games, from Who's Most Likely To and charades to the Left Right gift-passing story. They suit grown-ups, families and the office, and need nothing but a pen.",
    facts=[("Games", "12"), ("Ages", "Teens and adults; most work for families"), ("Group size", "Any, from 4 upwards"), ("Prep", "Print and cut, about 10 minutes")],
    best=["Grown-ups' Christmas parties", "Family gatherings after dinner", "Office Christmas parties", "Last-minute hosts who need games tonight"],
    how=["Print the games you want (you don't need all 12 in one night).", "Cut out the card games such as charades and Would You Rather.", "Start with an icebreaker like Find Someone Who, then move to Who's Most Likely To.", "Finish with the Left Right Christmas Story if you're swapping gifts."],
    faq=[("Which Christmas party games are best for adults?", "Who's Most Likely To, Would You Rather and Christmas charades get the most laughs with grown-ups. All three are in this pack."),
         ("Do I need any props?", "No. A pen for each player is enough. For the Left Right game you'll need a small wrapped gift."),
         ("Are the answers included?", "Yes. Every quiz-style game has an answer key.")],
    guides=["printable-christmas-games-for-adults", "left-right-christmas-game", "christmas-games-for-large-groups"])

P["christmas-family-quiz"] = dict(
    title="Printable Christmas Family Quiz: 100 Questions & Answers",
    meta="A ready-to-host Christmas quiz: 10 rounds, 100 questions, 2 easy kids' rounds, quizmaster pages, team answer sheets and a full answer key.",
    answer="A ready-made Christmas quiz with 10 rounds of 10 questions, two of them written for kids. The quizmaster reads from the printed pages, teams write on the answer sheets, and the answer key settles every argument.",
    facts=[("Questions", "100 in 10 rounds"), ("Ages", "8 adult rounds + 2 kids' rounds"), ("Group size", "Teams of any size"), ("Time", "45 to 90 minutes")],
    best=["Christmas Day after dinner", "Family quiz nights", "Office or PTA quiz nights", "Video-call quizzes with relatives"],
    how=["Print the quizmaster pages for yourself and one answer sheet per team.", "Split into teams, mixing ages so the kids' rounds matter.", "Read each round aloud, then swap sheets to mark.", "Add up the scores on the scoreboard and crown the winners."],
    faq=[("How long does a 100-question Christmas quiz take?", "About 45 to 90 minutes, depending on how much chat there is between rounds. You can play fewer rounds for a shorter quiz."),
         ("Is it suitable for children?", "Yes. Two of the 10 rounds are written for kids, so mixed-age teams work well."),
         ("Can I host it on a video call?", "Yes. Read the questions aloud and ask each household to write answers on its own sheet.")],
    guides=["christmas-quiz-questions-and-answers", "christmas-games-for-large-groups", "boxing-day-games"])

P["christmas-bingo"] = dict(
    title="Christmas Bingo Printable: 30 Picture + 30 Word Cards",
    meta="Printable Christmas bingo with 60 different cards: 30 picture cards for little ones, 30 word cards for readers and grown-ups, plus calling cards.",
    answer="Sixty different Christmas bingo cards: picture cards for children who can't read yet and word cards for everyone else. With 60 cards you can run a game for a big family or a whole class.",
    facts=[("Cards", "60 different (30 picture, 30 word)"), ("Ages", "About 3 to 93"), ("Group size", "Up to 30 per version")],
    best=["Families with young children and grandparents", "Classroom Christmas parties", "Care homes and community groups", "Large groups where everyone plays at once"],
    how=["Print one card per player: picture cards for little ones, word cards for readers.", "Cut out the picture calling cards and put them in a bowl or hat.", "Draw a card, call it out, and players mark it off.", "First to a line or a full card shouts BINGO and wins."],
    faq=[("How many people can play this Christmas bingo?", "Up to 30 with each version, because every card is different. Mix picture and word cards for up to 60 players."),
         ("Can toddlers play?", "Yes. The picture cards need no reading, so children from about 3 can join in with a little help."),
         ("What do we use as counters?", "Anything small: buttons, sweets, chocolate coins or a pen to cross squares off.")],
    guides=["christmas-games-for-kids", "christmas-games-for-large-groups", "christmas-dinner-table-games"])

P["christmas-scavenger-hunt"] = dict(
    title="Christmas Scavenger Hunt for Kids: 24 Rhyming Clues",
    meta="Two indoor Christmas scavenger hunts for kids aged 4 to 10: 24 rhyming clues leading to a treat or hidden present, with setup sheets.",
    answer="Two rhyming clue trails that send children around the house to find a treat or a hidden present. Each hunt has 12 clues and a setup sheet, so a grown-up can hide everything in about 10 minutes.",
    facts=[("Clues", "24 (two hunts of 12)"), ("Ages", "4 to 10"), ("Where", "Indoors"), ("Prep", "About 10 minutes")],
    best=["Christmas morning, to find the last present", "Christmas Eve excitement", "Rainy days in the holidays", "Kids' Christmas parties"],
    how=["Choose the House Hunt or the Present Hunt.", "Use the setup sheet to hide each clue in the right spot.", "Hand the first clue to the children.", "Each rhyme leads to the next clue, ending at the prize."],
    faq=[("What age is the Christmas scavenger hunt for?", "Ages 4 to 10. Younger children may need a grown-up to read the rhymes."),
         ("Do I need a big house?", "No. The clues use everyday places that every home has, such as the fridge, a bed and the sofa."),
         ("Can I write my own clues?", "Yes. There are 6 blank clue cards to add your own.")],
    guides=["christmas-scavenger-hunt-clues-for-kids", "indoor-scavenger-hunt-for-kids", "treasure-hunt-clues-for-kids"])

P["christmas-mega-bundle"] = dict(
    title="Christmas Games Mega Bundle: Quiz, Bingo, Hunt & Games",
    meta="Four printable Christmas packs in one: 12 party games, a 100-question quiz, a 24-clue scavenger hunt and 60 bingo cards. Instant download.",
    answer="Our four most popular Christmas packs together: party games, a 100-question family quiz, a kids' scavenger hunt and 60 bingo cards. It covers a whole family Christmas and costs less than buying the four separately.",
    facts=[("Packs", "4"), ("Ages", "Kids to grandparents"), ("Group size", "Small family to large group")],
    best=["Family Christmases with kids and adults", "Hosting Christmas Day and Boxing Day", "Gifting to a friend who's hosting"],
    how=["Unzip the A4 or US Letter folder on a computer.", "Print the scavenger hunt for the morning, bingo for the afternoon, the quiz for the evening.", "Keep the files to print again next year."],
    faq=[("What's the difference between the Mega Bundle and the Ultimate Bundle?", "The Mega Bundle has four family packs. The Ultimate Bundle adds the Office Christmas Party pack and the Christmas Dinner Table pack."),
         ("Do I need to unzip the files?", "Yes, unzip them on a computer first. Then each pack is a normal PDF you can print.")],
    guides=["christmas-games-for-kids", "boxing-day-games", "christmas-quiz-questions-and-answers"])

P["christmas-emoji-games"] = dict(
    title="Christmas Emoji Quiz Printable: Songs, Films & Pictionary",
    meta="60 Christmas emoji puzzles: guess the song, guess the movie and emoji pictionary, plus a TV/Zoom screen edition and full answer key.",
    answer="Sixty Christmas emoji puzzles: guess the song, guess the film and emoji pictionary. Print them for the table or put the screen edition on the TV, and the whole room shouts answers.",
    facts=[("Puzzles", "60"), ("Ages", "About 7 to adult"), ("Formats", "Print + TV/Zoom screen edition")],
    best=["Family Christmas and Boxing Day", "Office parties and team calls", "Classroom end-of-term fun", "Zoom quizzes with family far away"],
    how=["Print a sheet per team, or open the screen edition on your TV or laptop.", "Set a timer for each round: songs, films, then pictionary.", "Swap sheets and mark with the answer key.", "Try the make-your-own page for a bonus round."],
    faq=[("Can we play the Christmas emoji quiz on a TV?", "Yes. The screen edition shows every clue as a big 16:9 slide, with answers after each round."),
         ("Is it hard?", "It's mixed. Some clues are instant, some take a minute, so kids and adults both get some right."),
         ("Are the answers included?", "Yes, there's a full answer key.")],
    guides=["office-christmas-party-games", "christmas-games-for-large-groups", "boxing-day-games"])

P["christmas-escape-room"] = dict(
    title="Christmas Escape Room for Kids Printable (Ages 6+)",
    meta="The Frozen Sleigh: a printable Christmas escape room for kids 6+. Six puzzles, a read-aloud story, hint cards and answer key. 2 to 6 players.",
    answer="A printable Christmas escape room where children crack six puzzles to free Santa's frozen sleigh before midnight. It's made for ages 6 and up, plays in 45 to 60 minutes, and a grown-up runs it from the easy guide.",
    facts=[("Ages", "6+ (younger with a grown-up)"), ("Players", "2 to 6"), ("Time", "45 to 60 minutes"), ("You need", "Pencils and scissors")],
    best=["Christmas Eve, to fill the wait", "A Christmas Eve box activity", "Kids' Christmas parties", "Classrooms in the last week of term"],
    how=["Read the grown-up's guide and put each puzzle in its labelled envelope.", "Read the story aloud to start the clock.", "Children solve each puzzle and write the code on the lock sheet.", "Use the hint cards if they get stuck, then reveal the Thaw Spell finale."],
    faq=[("What age is a printable Christmas escape room for?", "This one is for ages 6 and up. Younger children can play by teaming up with a grown-up."),
         ("How long does it take?", "Usually 45 to 60 minutes. Hint cards help if a team gets stuck."),
         ("Do I need padlocks or boxes?", "No. Codes are written on the lock sheet, so you only need pencils, scissors and envelopes.")],
    guides=["christmas-games-for-kids", "what-to-put-in-a-christmas-eve-box", "christmas-scavenger-hunt-clues-for-kids"])

P["christmas-eve-box-kit"] = dict(
    title="Christmas Eve Box Printables: Labels, Magic Key & Tags",
    meta="Printable Christmas Eve box kit: lid labels, Santa's magic key, reindeer food labels, film tickets, door hangers and a note from Santa.",
    answer="Printable labels and extras that turn any box into a Christmas Eve box: lid labels, tags, Santa's magic key, reindeer food labels, film night tickets and a note from Santa. You add the pyjamas, a film and hot chocolate.",
    facts=[("Pages", "16"), ("Ages", "Toddlers to tweens"), ("Prep", "Print on card or sticker paper")],
    best=["Families starting a Christmas Eve box tradition", "Homes without a chimney (Santa's magic key)", "Grandparents making a box for grandchildren"],
    how=["Print the lid label and stickers, ideally on sticker paper or card.", "Fill the box with pyjamas, a film, a story and hot chocolate.", "Tie on the 'what's in the box' tags.", "On Christmas Eve, hang the door sign and leave out the snack mat."],
    faq=[("What do you put in a Christmas Eve box?", "Usually new pyjamas, a Christmas film, a book, hot chocolate, a treat and reindeer food. The kit includes labels and tags for all of these."),
         ("Is the box included?", "No. This is the printable kit. Use any box you have."),
         ("What is Santa's magic key?", "A key tag with a poem for homes without a chimney, so Santa can let himself in.")],
    guides=["what-to-put-in-a-christmas-eve-box", "christmas-games-for-kids", "christmas-scavenger-hunt-clues-for-kids"])

P["secret-santa-kit"] = dict(
    title="Secret Santa Kit Printable: Questionnaire, Name Draw & Tags",
    meta="Run Secret Santa at work or home: fillable questionnaires, name draw slips, rules, gift tags, 60 gift ideas under £10 and two reveal games.",
    answer="Everything to run Secret Santa, from the invitation to the reveal. It has fillable questionnaires people can type and email, name draw slips, rules, gift tags, 60 gift ideas under £10 and two reveal games.",
    facts=[("Pages", "15 + fillable questionnaires"), ("Group size", "Any"), ("Editions", "Work, family and kids")],
    best=["Office Secret Santa organisers", "Families drawing names", "Friendship groups and clubs", "Remote teams (fillable forms)"],
    how=["Send the invitation to the group.", "Everyone fills in a questionnaire on screen or on paper.", "Draw names with the slips and record them on the organiser's master list.", "On the day, play Guess Your Secret Santa or Steal Santa to reveal."],
    faq=[("How do you organise a Secret Santa at work?", "Set a budget and date, collect questionnaires, draw names privately and keep a master list. The 6-step guide in this kit walks you through it."),
         ("Can people fill in the questionnaire without printing?", "Yes. The fillable versions can be typed, saved and emailed."),
         ("What's the gift budget in the ideas list?", "The UK edition has 60 ideas under £10. The US edition uses $10.")],
    guides=["secret-santa-questions-for-coworkers", "office-christmas-party-games", "left-right-christmas-game"])

P["christmas-guess-the-price"] = dict(
    title="Christmas Guess the Price Game Printable (UK £ & US $)",
    meta="Guess what 30 Christmas favourites cost, from a 6ft tree to crackers. UK £ and US $ editions, bonus Higher or Lower round and answer key.",
    answer="A Christmas guessing game where players estimate what 30 festive items cost, from a real tree to a box of crackers. Closest wins, and it soon shows who really does the Christmas shopping.",
    facts=[("Items", "30 + 12 Higher or Lower"), ("Players", "Up to 16 players or teams"), ("Editions", "UK £ and US $")],
    best=["Family Christmas Day", "Office parties", "Mixed groups of adults and teens"],
    how=["Hand out a round sheet to each player or team.", "Everyone writes their price guesses.", "Read out the answers and score: closest wins, or closest without going over.", "Finish with the Higher or Lower bonus round."],
    faq=[("Are the prices up to date?", "The answer key uses typical 2026 prices and has a column to write in today's prices."),
         ("Is there a UK version?", "Yes. The A4 files are priced in pounds; the US Letter files in dollars.")],
    guides=["printable-christmas-games-for-adults", "office-christmas-party-games", "christmas-games-for-large-groups"])

P["beat-the-minute-christmas-games"] = dict(
    title="Christmas Minute to Win It Games: 36 Printable Challenges",
    meta="36 Christmas minute-to-win-it style challenges using things you already have, with illustrated game cards, supplies list and score sheet.",
    answer="Thirty-six 60-second Christmas challenges, in the style of the TV game, using things you already have at home. Each illustrated card explains what you need, how to play and how to win.",
    facts=[("Games", "36 one-minute challenges"), ("Ages", "About 6 to adult"), ("Supplies", "Everyday household items")],
    best=["Loud family parties", "Office Christmas parties", "Kids' parties and sleepovers", "Large groups split into teams"],
    how=["Use the game picker to choose 6 to 10 challenges.", "Gather supplies with the checklist.", "Run them in order with the host running order and a timer.", "Keep score and crown the champion."],
    faq=[("What do I need for minute to win it Christmas games?", "Everyday things like candy canes, biscuits, cotton wool, cups and balloons. The supplies checklist lists them all."),
         ("Can adults and kids play together?", "Yes. Most challenges work for any age, so mixed teams are fun.")],
    guides=["christmas-games-for-large-groups", "office-christmas-party-games", "boxing-day-games"])

P["gift-exchange-dice-game"] = dict(
    title="Christmas Gift Exchange Dice Game Printable (Swap & Steal)",
    meta="Roll the dice and the presents move: swap, steal, pass left. Printable Christmas gift exchange game with 3 charts, twist cards and paper dice.",
    answer="A dice game for gift swaps: roll and the presents get swapped, stolen or passed left until a secret timer goes off. It takes 2 minutes to set up and comes with classic, cheeky and kids' charts.",
    facts=[("Charts", "Classic, Naughty or Nice, Kids'"), ("Players", "Any group"), ("Prep", "About 2 minutes")],
    best=["Family gift swaps", "Office Secret Santa alternatives", "Friends' Christmas parties"],
    how=["Everyone brings a wrapped gift and sits in a circle.", "Set a hidden timer (5 to 15 minutes).", "Take turns to roll and follow the chart.", "When the timer rings, keep whatever you're holding."],
    faq=[("Do I need real dice?", "No. Two fold-up paper dice are included."),
         ("Is there a version for kids?", "Yes. The Kids' Chart is gentle and avoids steals that cause tears.")],
    guides=["left-right-christmas-game", "office-christmas-party-games", "christmas-games-for-large-groups"])

P["giant-christmas-word-search"] = dict(
    title="Giant Christmas Word Search Printable Poster (100 Words)",
    meta="A giant 100-word Christmas word search: print it as a poster or tile 9 home-printed pages. Includes an easy 60-word puzzle and answer keys.",
    answer="A 100-word Christmas word search on a huge 30 by 40 grid. Print it as a poster at a print shop or tape 9 home-printed pages together, then pin it up for the whole family to work on through December.",
    facts=[("Words", "100 (plus an easy 60-word puzzle)"), ("Sizes", "Posters up to A1/24x36in, or 9 tiled pages"), ("Ages", "Readers of all ages")],
    best=["Family kitchens in December", "Classrooms and school corridors", "Care homes", "Christmas Day downtime"],
    how=["Print the poster size you want, or the 9 tiled pages at home.", "Tape the tiles together and pin it to a wall or door.", "Everyone ticks off words on the Who Found It? checklist.", "Check with the answer key at the end."],
    faq=[("Can I print the giant word search at home?", "Yes. Print the 9 tiled pages on A4 or US Letter and tape them together."),
         ("Is there an easier version for kids?", "Yes, a 60-word puzzle for younger children is included.")],
    guides=["christmas-games-for-kids", "boxing-day-games"])

P["ugly-christmas-sweater-party-kit"] = dict(
    title="Ugly Christmas Jumper Party Kit Printable: Ballots & Games",
    meta="Ugly Christmas jumper party printables: contest ballots, 6 awards, jumper bingo, icebreakers, photo booth props, bunting and invitations.",
    answer="Everything for an ugly Christmas jumper party: contest ballots, award certificates, jumper bingo, icebreaker games, photo booth props and bunting. The A4 edition says jumper and the US Letter edition says sweater.",
    facts=[("Pages", "33"), ("Group size", "Any"), ("Editions", "Jumper (UK) and sweater (US)")],
    best=["Christmas Jumper Day at work or school", "Office Christmas parties", "Friends' Christmas get-togethers"],
    how=["Send the fill-in invitations.", "Print the signs, bunting and photo booth props.", "Play bingo and Whose Jumper Is It? while people arrive.", "Vote with the ballots and hand out the awards."],
    faq=[("What games do you play at an ugly jumper party?", "Ugly jumper bingo, Find Someone Who, Whose Jumper Is It? and Would You Rather are all in this kit, plus a voting contest."),
         ("Is it UK or US?", "Both. A4 files say jumper, US Letter files say sweater.")],
    guides=["office-christmas-party-games", "christmas-games-for-large-groups"])

P["christmas-cookie-exchange-kit"] = dict(
    title="Christmas Cookie Exchange Kit Printable: Invites & Ballots",
    meta="Host a Christmas cookie swap: planner, invitations, recipe cards, allergy labels, tasting scorecards, ballots, bingo and award certificates.",
    answer="A printable kit to host a Christmas cookie swap: planner, invitations, recipe cards, allergy labels, tasting scorecards, voting ballots and a Cookie Champion certificate.",
    facts=[("Pages", "29"), ("Group size", "Any"), ("Includes", "Allergy labels")],
    best=["Neighbourhood and friends' cookie swaps", "Office baking contests", "Church and school fundraisers"],
    how=["Plan the guest list and send the invitations.", "Ask bakers to fill in a recipe card and allergy label.", "Taste, score and vote.", "Crown the Cookie Champion and swap recipes."],
    faq=[("How does a cookie exchange work?", "Each guest bakes a batch, brings it to share, and everyone leaves with a mix of cookies and the recipes. The kit explains it step by step."),
         ("Are there allergy labels?", "Yes, there are baked-by and allergy labels for every plate.")],
    guides=["christmas-games-for-large-groups", "office-christmas-party-games"])

P["kids-christmas-activities"] = dict(
    title="Kids' Christmas Activity Pack: 22 Printable Pages",
    meta="22 Christmas activity pages for kids: mazes, spot the difference, colouring, word search, design a jumper and more. Answer keys included.",
    answer="Twenty-two Christmas activity pages to keep children busy in the holidays: mazes, spot the difference, colouring, counting, word puzzles and drawing. Print one page or the whole pack.",
    facts=[("Pages", "22"), ("Ages", "About 4 to 9"), ("Prep", "None, just print")],
    best=["The Christmas holidays", "Restaurant and travel boredom", "Kids' tables at Christmas dinner", "Classroom early finishers"],
    how=["Print the pages that suit your child's age.", "Staple them into a little activity book.", "Check answers with the answer keys."],
    faq=[("What age is this Christmas activity pack for?", "Roughly ages 4 to 9. There's an easy and a tricky maze so different ages can share it."),
         ("Do I need anything else?", "Just pencils and colouring pens.")],
    guides=["christmas-games-for-kids", "christmas-dinner-table-games"])

P["advent-activity-calendar"] = dict(
    title="Printable Advent Activity Calendar: 24 Family Activities",
    meta="Screen-free advent calendar cards: 24 family activities and 24 acts of kindness to pop in any advent calendar, plus a countdown chart.",
    answer="A screen-free advent calendar: 24 family activity cards and 24 kindness cards to cut out and drop into any advent calendar. There are blank cards to add your own ideas.",
    facts=[("Cards", "48 + 12 blanks"), ("Ages", "Families with kids"), ("Use", "Any advent calendar, envelopes or a jar")],
    best=["Families wanting less chocolate, more time together", "Teachers running a class advent", "Reusable advent calendars"],
    how=["Cut out the cards.", "Pop one activity or kindness card into each day of your calendar.", "Colour in the countdown chart each day.", "Write your favourite moments on the memories page."],
    faq=[("What goes in an activity advent calendar?", "One small activity a day, such as making paper snowflakes, a Christmas film night or a walk to see lights. There are 24 ideas here plus 24 kindness ideas."),
         ("Can I start it late?", "Yes. Pick any cards and count down from whatever day you start.")],
    guides=["christmas-games-for-kids", "what-to-put-in-a-christmas-eve-box"])

P["letter-to-santa"] = dict(
    title="Letter to Santa Printable Kit with Reply from Santa",
    meta="Printable letter to Santa kit: Dear Santa letters, wish list, a fill-in reply from Santa, Nice List certificate, reindeer food tags and more.",
    answer="Everything for writing to Santa and for Santa writing back: letters for little ones and older kids, a wish list, a fill-in reply from Santa and a Nice List certificate for Christmas morning.",
    facts=[("Printables", "10"), ("Ages", "Toddlers to about 10")],
    best=["Families keeping the magic alive", "Christmas Eve boxes", "Classroom letter-writing"],
    how=["Children fill in their Dear Santa letter and wish list.", "Post it in a 'North Pole Express' labelled envelope.", "Fill in Santa's reply in secret.", "Leave the reply and Nice List certificate out on Christmas morning."],
    faq=[("Is there a reply from Santa?", "Yes. A fill-in reply from Santa is included, plus a Nice List certificate."),
         ("Which ages is it for?", "There's a draw-and-write letter for little ones and a lined letter for older children.")],
    guides=["what-to-put-in-a-christmas-eve-box", "christmas-games-for-kids"])

P["christmas-dinner-table"] = dict(
    title="Christmas Dinner Table Games & Place Cards Printable",
    meta="Christmas dinner table printables: 12 place cards, a menu, dinner bingo, 24 conversation cards, 24 cracker jokes and a 20-question table quiz.",
    answer="Printables for the Christmas dinner table: place cards and a menu to set the scene, plus bingo, conversation cards, cracker jokes and a 20-question quiz to play between courses.",
    facts=[("Place cards", "12"), ("Games", "Bingo, table talk, jokes, quiz"), ("Group size", "Up to 12 per print")],
    best=["Hosting Christmas dinner", "Keeping kids at the table", "Families who need a conversation starter"],
    how=["Print and fold the place cards; write names on them.", "Set the menu card on the table.", "Put conversation cards and jokes by each plate.", "Play bingo or the quiz between courses."],
    faq=[("What games can you play at the Christmas dinner table?", "Christmas dinner bingo, Table Talk conversation cards, cracker jokes and a short quiz all work without anyone leaving their seat."),
         ("How many place cards are there?", "12 folding place cards. Print more for bigger tables.")],
    guides=["christmas-dinner-table-games", "christmas-cracker-jokes", "boxing-day-games"])

P["classroom-christmas"] = dict(
    title="Classroom Christmas Pack: Picture Bingo & Worksheets",
    meta="Low-prep classroom Christmas pack: 30 picture bingo cards (no reading needed), worksheets for ages 4 to 9, story starters and star awards.",
    answer="Low-prep Christmas fun for a whole class: 30 picture bingo cards that need no reading, worksheets for ages 4 to 9, story starters and certificates to finish the term.",
    facts=[("Bingo cards", "30, all different"), ("Ages", "4 to 9"), ("Class size", "Up to 30")],
    best=["The last week of the autumn term", "KS1 and early KS2 classes", "Wet play and early finishers", "Teaching assistants and supply teachers"],
    how=["Print one bingo card per child and cut the caller cards.", "Play picture bingo as a whole class.", "Hand out worksheets by age: picture sums for 4 to 6, maths problems for 6 to 9.", "Finish with the Christmas Star Award certificates."],
    faq=[("Can the whole class play the bingo at once?", "Yes. There are 30 different cards, so up to 30 children can play."),
         ("Is it suitable for Reception?", "Yes. The picture bingo and picture sums work for ages 4 to 6.")],
    guides=["christmas-games-for-kids", "christmas-games-for-large-groups"])

P["office-christmas-party"] = dict(
    title="Office Christmas Party Games Printable (Work-Safe)",
    meta="10 work-safe office Christmas party games: icebreakers, bingo, quiz, Two Truths and a Lie, Secret Santa sign-up and 12 awards.",
    answer="Ten work-safe games and extras for the office Christmas party, from the Secret Santa sign-up to the end-of-night awards. Everything works in person and on video calls.",
    facts=[("Games", "10"), ("Group size", "8 to 40"), ("Works", "In person and on video calls")],
    best=["Office Christmas parties and lunches", "Remote and hybrid teams", "Team managers with no time to plan"],
    how=["Send the Secret Santa sign-up a couple of weeks before.", "Start with Find a Colleague Who as people arrive.", "Run the quiz or office bingo in teams.", "Hand out the 12 Office Christmas Awards to finish."],
    faq=[("What are good games for a work Christmas party?", "Icebreakers like Find a Colleague Who, office bingo, a short team quiz and Two Truths and a Lie. They're all in this pack and safe for work."),
         ("Can we play over Teams or Zoom?", "Yes. Every game works on a video call.")],
    guides=["office-christmas-party-games", "secret-santa-questions-for-coworkers", "christmas-games-for-large-groups"])

P["kids-christmas-bundle"] = dict(
    title="Kids' Christmas Bundle: Activities, Advent & Santa Letters",
    meta="Three kids' Christmas packs in one: 22 activity pages, a 48-card advent activity calendar and a letter to Santa kit. Instant download.",
    answer="Three of our children's Christmas packs together: 22 activity pages, a 48-card advent activity calendar and a letter to Santa kit. It covers December from day 1 to Christmas morning.",
    facts=[("Packs", "3"), ("Ages", "About 3 to 10")],
    best=["Parents and grandparents planning December", "Childminders and nurseries", "A gift for a family with young kids"],
    how=["Unzip the folder for your paper size.", "Start the advent cards on 1 December.", "Use the activity pages for the holidays.", "Write to Santa in early December and fill in his reply for Christmas morning."],
    faq=[("What's in the kids' Christmas bundle?", "The Kids' Christmas Activity Pack, the Advent Activity Calendar and the Letter to Santa Kit."),
         ("Is it cheaper than buying them separately?", "Yes, the bundle costs less than the three packs on their own.")],
    guides=["christmas-games-for-kids", "what-to-put-in-a-christmas-eve-box"])

from product_seo_party import P as _PARTY  # noqa: E402
from product_seo_planners import P as _PLAN  # noqa: E402
P.update(_PARTY)
P.update(_PLAN)
