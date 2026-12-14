"""Seasonal guides for January to March (Burns Night first)."""
from guides import prod

BURNS_GAMES = [
    ("A Burns Night quiz", "The easiest way to fill the gap between courses. Play in teams of three or four with a round on Robert Burns, a round on Scotland and a round on Scottish food. There are 20 free questions with answers further down this page."),
    ("Speak Scots!", "Read out a Scots word, such as <em>dreich</em>, <em>bairn</em>, <em>glaikit</em> or <em>braw</em>, and teams write down what they think it means. Score a point for each correct answer and a bonus point for the funniest wrong one."),
    ("Burns Night bingo", "Bingo cards filled with things that happen on the night: the bagpipes, the haggis, a kilt, someone reciting a poem, someone getting the words of Auld Lang Syne wrong. Guests tick them off as the evening goes on, so it runs in the background."),
    ("Haggis hurling", "A real Scottish pastime. Throw a haggis, or a haggis-shaped beanbag or a pair of rolled-up socks, as far as you can from a fixed line. Have kids' and grown-ups' throwing lines, and the longest throw wins."),
    ("Finish the line", "Read the start of a famous Burns line and teams finish it, for example \"My love is like a red, red...\" (rose) or \"The best laid schemes o' mice an'...\" (men). It's a gentle way to introduce the poems."),
    ("Recite a verse", "Give each guest a short verse to read aloud in their best Scots accent and let the table vote on the best performance. The Selkirk Grace is short enough for children to try."),
    ("Ceilidh dancing", "Clear the table away and try a simple ceilidh dance like the Gay Gordons or Strip the Willow. Online videos show the steps in a couple of minutes."),
    ("Guess the Scottish word", "Like charades, but with Scottish things: a kilt, the Loch Ness Monster, tossing the caber, Irn-Bru, a bagpipe. No reading needed, so it works for younger children."),
]

BURNS_QUIZ = [
    ("When was Robert Burns born?", "25 January 1759, which is why Burns Night is on 25 January"),
    ("In which Ayrshire village was Burns born?", "Alloway"),
    ("What is Robert Burns often affectionately called?", "Rabbie (also the Ploughman Poet and the Bard of Ayrshire)"),
    ("What was the name of Burns' first book of poems, published in Kilmarnock in 1786?", "Poems, Chiefly in the Scottish Dialect"),
    ("Burns' poem 'To a Mouse' gave the title to which John Steinbeck novel?", "Of Mice and Men"),
    ("In 'Tam o' Shanter', what is the name of Tam's horse?", "Meg (Maggie)"),
    ("Which famous ship is named after the 'cutty sark' worn by the witch in 'Tam o' Shanter'?", "The Cutty Sark"),
    ("Complete the line: 'O my Luve is like a red, red...'", "Rose"),
    ("What does 'auld lang syne' roughly mean?", "Old long since, or days gone by"),
    ("What job did Burns take with the government later in life?", "Exciseman (a tax collector)"),
    ("What was the name of Burns' wife?", "Jean Armour"),
    ("In which town did Burns die in 1796?", "Dumfries"),
    ("Which poem is read to the haggis at a Burns Supper?", "Address to a Haggis"),
    ("What are neeps and tatties?", "Turnips (swede) and potatoes"),
    ("Which instrument traditionally plays the haggis in?", "The bagpipes"),
    ("Cullen skink is a soup made with which smoked fish?", "Haddock"),
    ("Which Scottish pudding is made with raspberries, cream, honey, oats and whisky?", "Cranachan"),
    ("What is the main speech about Burns' life at a Burns Supper called?", "The Immortal Memory"),
    ("Which toast is answered by the 'Reply to the Toast to the Lassies'?", "The Toast to the Lassies"),
    ("What short prayer is said before a Burns Supper?", "The Selkirk Grace"),
]


def _burns_html():
    out, toc = [], []
    for i, (title, text) in enumerate(BURNS_GAMES, 1):
        sid = f"g{i}"
        toc.append((sid, f"{i}. {title}"))
        out.append(f'<h2 id="{sid}">{i}. {title}</h2><p>{text}</p>')
        if i == 1:
            out.append(prod("burns-night-party-pack", "Burns Night Party Pack", "Running order, 4 toast cards, a 30-question quiz, Scots word game, bingo, menu and place cards."))
    toc.append(("quiz", "20 Burns Night quiz questions"))
    out.append('<h2 id="quiz">20 Burns Night quiz questions and answers</h2>'
               '<p>Read them out as one round or split them into two rounds of ten. Answers are in brackets.</p><ol>')
    out += [f"<li>{q} <b>({a})</b></li>" for q, a in BURNS_QUIZ]
    out.append("</ol>")
    toc.append(("order", "Burns Supper running order"))
    out.append('<h2 id="order">A simple Burns Supper running order</h2><ol>'
               "<li>Welcome the guests and say the Selkirk Grace.</li>"
               "<li>Serve the starter, often Scotch broth or cullen skink.</li>"
               "<li>Pipe in the haggis, then read the Address to a Haggis.</li>"
               "<li>Toast the haggis and serve it with neeps and tatties.</li>"
               "<li>Give the Immortal Memory speech about Burns' life.</li>"
               "<li>Serve dessert, such as cranachan.</li>"
               "<li>Give the Toast to the Lassies and the Reply.</li>"
               "<li>Play games, read poems and dance.</li>"
               "<li>Stand, cross arms, join hands and sing Auld Lang Syne.</li></ol>")
    out.append(prod("burns-night-party-pack", "Want it all printed and ready?", "The Burns Night Party Pack has the 10-step running order, toast cards to read from, a 30-question quiz and place cards."))
    return "".join(out), toc


_bh, _bt = _burns_html()

SEASONAL_GUIDES = [
    dict(slug="burns-night-games", cat="Burns Night", date="2026-12-14", mins=6,
         title="8 Burns Night games and a 20-question Burns Night quiz (with answers)",
         seo_title="Burns Night Games & Quiz: 8 Ideas + 20 Questions",
         meta="8 Burns Night games for families and adults, plus a free 20-question Burns Night quiz with answers and a simple Burns Supper running order.",
         teaser="Quiz questions, Scots word games, haggis hurling and the running order for the night.",
         image="burns-night-party-pack-1.jpg",
         answer="The best Burns Night games are a Burns Night quiz, a Speak Scots! word game, Burns Night bingo and haggis hurling. They work for families and adults, need little more than paper and a pen, and fit between the courses of a Burns Supper on 25 January.",
         html=_bh, toc=_bt,
         faq=[("When is Burns Night?", "Every year on 25 January, the birthday of the poet Robert Burns, who was born in 1759."),
              ("What games can kids play on Burns Night?", "Haggis hurling with a beanbag, Guess the Scottish word, and Burns Night bingo all work for children and need no reading."),
              ("What happens at a Burns Supper?", "Guests say the Selkirk Grace, pipe in the haggis, read the Address to a Haggis, give the Immortal Memory and the Toast to the Lassies, then sing Auld Lang Syne at the end."),
              ("How many questions should a Burns Night quiz have?", "Twenty to thirty is plenty for a dinner party. Split them into two or three rounds between courses.")]),
]
