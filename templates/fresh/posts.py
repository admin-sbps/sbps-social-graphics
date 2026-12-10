"""Data for fresh.py. One entry per graphic: (name, kind, formats, data).
Testimonials are quoted exactly as they appear on SuperBowlPoolSite.com."""

FUND = "SuperBowlPoolSite.com/football-squares-fundraiser"
EYEBROW = "What our commissioners say"

JENNIFER = dict(theme="forest", eyebrow=EYEBROW,
                quote="We use the Super Bowl Pool Site every year to raise money for our yearly team softball trip!",
                name="Coach Jennifer F.", team="Lightning 12U Girls Softball", place="Long Island, NY")
CINDY = dict(theme="paper", eyebrow=EYEBROW, quote="Makes watching the game so much more fun!",
             name="Cindy D.", team="Eagles Jr. Hockey", place="Chicago, IL",
             filled=[2, 11, 12, 24, 33, 35, 47, 58, 61, 66, 72, 79, 84, 90, 97])
TIM = dict(theme="purple", eyebrow=EYEBROW,
           quote="The absolute BEST way to raise money for a youth team. Believe me, I've tried them all.",
           name="Tim S.", team="FC Strikers 12U", place="Dallas, TX",
           filled=[5, 16, 18, 21, 30, 44, 49, 53, 62, 68, 75, 83, 86, 91, 99])

MA = [("Boston Latin", "Boston English", "Since 1887"), ("Malden", "Medford"), ("Fitchburg", "Leominster"),
      ("Natick", "Framingham"), ("Winchester", "Woburn"), ("Marblehead", "Swampscott"), ("Beverly", "Salem"),
      ("Attleboro", "North Attleborough"), ("Foxborough", "Mansfield"), ("BC High", "Catholic Memorial"),
      ("Xaverian", "St. John's Prep")]
CT = [("Norwich Free Academy", "New London", "Since 1875"), ("Greenwich", "Staples (Westport)"),
      ("Ansonia", "Naugatuck"), ("Derby", "Shelton"), ("Hillhouse", "Wilbur Cross", "Elm City Bowl"),
      ("Southington", "Cheshire", "Apple Valley Classic"), ("Fairfield Ludlowe", "Fairfield Warde"),
      ("Stamford", "Westhill")]
RI_NE = ["Rhode Island", ("Westerly", "Stonington, CT", "Since 1911"), ("Cranston East", "Cranston West"),
         ("East Providence", "La Salle"), "Elsewhere in the Northeast",
         ("Easton, PA", "Phillipsburg, NJ", "Lafayette College"), ("Vineland", "Millville, NJ", "Since 1893"),
         ("Central", "Northeast", "Philly, 1890s"), ("Fordham Prep", "Xavier", "NYC Turkey Bowl"),
         ("Portland", "Deering", "Maine")]
OLDEST = [("Norwich Free Academy", "New London", "1875"), ("Boston Latin", "Boston English", "1887"),
          ("Vineland", "Millville", "1893"), ("Central", "Northeast", "1890s"),
          ("Westerly", "Stonington", "1911"), ("Easton", "Phillipsburg", "PA vs NJ"),
          ("Hillhouse", "Wilbur Cross", "Elm City Bowl"), ("Southington", "Cheshire", "Apple Valley"),
          ("Fordham Prep", "Xavier", "Turkey Bowl"), ("Malden", "Medford", "Mass.")]

LAND_PROGRAM = """
.land .band{padding:5rem 8rem 3.4rem}
.land .band h2{font-size:9rem}
.land .band .count{bottom:3.4rem;right:8rem}
.land .band .count b{font-size:9rem}
.land .rows{columns:2;column-gap:7rem;padding:2rem 8rem 0}
.land .row{break-inside:avoid;padding:1.55rem 0}
.land .row .m{font-size:3.5rem}
.land .row .n{font-size:1.9rem}
.land .pfoot{padding:0 8rem 4.5rem}
"""
PIN_PROGRAM = """
.f2x3 .row{padding:2.5rem 0}
.f2x3 .row .m{font-size:4.4rem}
.f2x3 .band h2{font-size:12rem}
"""

POSTS = [
    # testimonials
    ("quote-jennifer", "quote", ["4x5", "9x16", "16x9"], JENNIFER),
    ("quote-cindy", "quote", ["4x5", "2x3", "16x9"], CINDY),
    ("quote-tim", "quote", ["4x5", "2x3", "16x9"], TIM),
    ("cta-testimonials", "cta", ["4x5"], dict(
        eyebrow="Your turn", title="Your team<br><em>is next.</em>", cause="to your team",
        lede="Make a free 100 square board for a Thanksgiving game, sell the squares to family and friends, and split the pot.",
        url_label=FUND)),

    # type your two teams
    ("form-texas-lsu", "form", ["16x9"], dict(
        eyebrow="Any game, any two teams", title="Your game.<br><em>Your two teams.</em>",
        lede="After you create your contest, open Basic Details and type the two team names into Top Team Label and Left Team Label.",
        contest="Texas at LSU Squares", top="LSU", left="TEXAS", url_label="SuperBowlPoolSite.com")),
    ("form-calvert-loyola", "form", ["2x3"], dict(
        eyebrow="Turkey Bowl, Baltimore", title="Run a board on<br><em>the Turkey Bowl.</em>",
        lede="Create your contest, then set the Top Team Label and Left Team Label to the two schools.",
        contest="Turkey Bowl Squares", top="CALVERT HALL", left="LOYOLA BLAKEFIELD")),
    ("form-boston", "form", ["4x5"], dict(
        eyebrow="Make one for your game", title="Two labels.<br><em>Any rivalry.</em>",
        lede="Create your contest, open Basic Details, and type the two schools into Top Team Label and Left Team Label.",
        contest="Latin vs English Squares", top="BOSTON LATIN", left="BOSTON ENGLISH")),
    ("form-malden-medford", "form", ["4x5"], dict(
        eyebrow="Not just the NFL", title="Your town's game<br><em>counts too.</em>",
        lede="Create your contest, then type your two teams into Top Team Label and Left Team Label.",
        contest="Rivalry Squares", top="MALDEN", left="MEDFORD")),

    # Thanksgiving rivalry program (Instagram carousel)
    ("rivalry-01-cover", "cover", ["4x5"], dict(
        ticket="Thanksgiving morning 2026", title="The other<br><em>Thanksgiving</em><br>games.",
        lede="Before the NFL kicks off, towns across the Northeast play rivalries that go back more than a century. 27 of them, by state.",
        states=["Massachusetts", "Connecticut", "Rhode Island", "NY", "NJ", "PA", "Maine"], hand="Swipe for yours")),
    ("rivalry-02-massachusetts", "program", ["4x5"], dict(
        eyebrow="Thanksgiving rivalries", title="Massachusetts", tag="The heart of the tradition", count=11,
        rows=MA, page="2 / 6", css=".row{padding:1.55rem 0}")),
    ("rivalry-03-connecticut", "program", ["4x5"], dict(
        eyebrow="Thanksgiving rivalries", title="Connecticut", tag="Home of the oldest one on the list", count=8,
        rows=CT, page="3 / 6")),
    ("rivalry-04-ri-northeast", "program", ["4x5"], dict(
        eyebrow="Thanksgiving rivalries", title="Rhode Island<br>and beyond", count=8, rows=RI_NE, page="4 / 6",
        css=".band h2{font-size:9rem}.row{padding:1.6rem 0}.sub{margin-top:2.4rem}")),
    ("rivalry-06-cta", "cta", ["4x5"], dict(
        eyebrow="Thanksgiving morning", title="Your town's game<br><em>can fund your team.</em>",
        cause="to the team or boosters",
        lede="One free board on the rivalry game, shared with families and alumni. Then run another on the NFL games that follow.",
        url_label="SuperBowlPoolSite.com/thx")),

    # rivalry list for Pinterest and X
    ("rivalry-classics", "program", ["2x3", "16x9"], dict(
        eyebrow="Save this", title="Ten Thanksgiving<br>classics", count=10, rows=OLDEST,
        fine="Type both schools into Top Team Label and Left Team Label to make a board for any of them.",
        css=LAND_PROGRAM + PIN_PROGRAM)),
]

# ---- Week of Dec 6, 2026
HOME = "SuperBowlPoolSite.com"
XMAS = "SuperBowlPoolSite.com/christmas-squares-fundraiser-online"
POSTS += [
    ("dec07-mnf-cowboys-seahawks", "matchup", ["4x5", "2x3"], dict(
        theme="paper", eyebrow="Monday Night Football", away="Cowboys", home="Seahawks",
        facts=["Mon Dec 7", "8:15 PM ET", "ESPN / ABC"],
        hook="One game, 100 squares, half the pot to your team. Set it up at lunch, share it by kickoff.",
        url_label=HOME)),
    ("dec08-holiday-fund", "cta", ["4x5", "2x3"], dict(
        eyebrow="Holiday fundraiser", title="Your team's<br><em>holiday fund.</em>", cause="to your team or cause",
        lede="Run a free 100 square board on a December game. Sell squares to family, fans and the office, then split the pot.",
        url_label=XMAS)),
    ("dec09-quote-tim-holiday", "quote", ["4x5", "9x16", "2x3"], dict(TIM, eyebrow="Holiday fundraiser season")),
    ("dec10-tnf-vikings-patriots", "matchup", ["4x5", "16x9", "9x16", "2x3"], dict(
        theme="forest", eyebrow="Thursday Night Football", away="Vikings", home="Patriots",
        facts=["Thu Dec 10", "8:15 PM ET", "Prime Video"],
        hook="Make tonight's game a team fundraiser. Sell the squares, split the pot, done by Friday.",
        url_label=HOME, filled=[1, 9, 22, 25, 38, 41, 47, 56, 64, 73, 77, 88, 92, 99])),
    ("dec12-form-army-navy", "form", ["4x5", "16x9", "9x16"], dict(
        eyebrow="Army vs Navy · Sat Dec 12", title="America's game.<br><em>Your board.</em>",
        lede="Create your contest, open Basic Details, and type ARMY and NAVY into Top Team Label and Left Team Label.",
        contest="Army Navy Squares", top="ARMY", left="NAVY", url_label=HOME)),
]

# ---- Rest of December 2026 (bowls, CFP, NFL prime time, Christmas)
FUNDR = "SuperBowlPoolSite.com/football-squares-fundraiser"
CFP_R1 = [("Indiana (9)", "BYU (8)", "Fri 12/18 · 8 PM · ESPN"),
          ("Iowa (11)", "Tennessee (6)", "Sat 12/19 · Noon · ABC"),
          ("Boise State (12)", "Texas (5)", "Sat 12/19 · 3:30 PM · TNT"),
          ("Texas Tech (10)", "Miami (7)", "Sat 12/19 · 7:30 PM · TNT")]
BIG = ""
BIGX = """
.row{flex-direction:column;align-items:flex-start;gap:1.2rem;padding:3.6rem 0}
.row .m{font-size:6.2rem}.row .n{font-size:3rem;letter-spacing:.14em}
.f9x16 .row{padding:5rem 0}.f9x16 .row .m{font-size:6.6rem}
.f2x3 .row{padding:4.4rem 0}.f2x3 .row .m{font-size:6rem}
.land .row{padding:2.6rem 0}.land .row .m{font-size:4.6rem}.land .row .n{font-size:2.4rem}
"""
POSTS += [
    ("dec13-snf-bills-packers", "matchup", ["4x5", "9x16"], dict(
        theme="navy", eyebrow="Sunday Night Football", away="Bills", home="Packers",
        facts=["Sun Dec 13", "8:20 PM ET", "NBC"],
        hook="Cold night at Lambeau, 100 squares, half the pot to your team.",
        url_label=HOME, filled=[4, 13, 26, 32, 45, 51, 59, 67, 74, 82, 88, 96])),
    ("dec14-cfp-first-round", "program", ["4x5", "2x3", "16x9", "9x16"], dict(
        eyebrow="College Football Playoff · First round", title="Four games.<br>Four boards.", count=4,
        rows=CFP_R1, url_label=HOME,
        fine="Times ET. Type both schools into Top Team Label and Left Team Label to make a board for any game.",
        css=LAND_PROGRAM + PIN_PROGRAM + BIGX)),
    ("dec15-form-bowl", "form", ["4x5", "2x3", "9x16"], dict(
        eyebrow="Bowl season", title="Any bowl game.<br><em>Your board.</em>",
        lede="Create your contest, open Basic Details, and type the two schools into Top Team Label and Left Team Label.",
        contest="Bowl Game Squares", top="TEXAS", left="BOISE STATE", url_label=HOME)),
    ("dec16-bowl-fund", "cta", ["4x5", "2x3", "9x16"], dict(
        eyebrow="Bowl season fundraiser", title="Bowl games<br><em>fund teams.</em>", cause="to your team or cause",
        lede="Pick one playoff game, make a free 100 square board, and send the link to families, alumni and fans.",
        url_label=FUNDR)),
    ("dec17-tnf-49ers-chargers", "matchup", ["4x5", "16x9", "9x16", "2x3"], dict(
        theme="paper", eyebrow="Thursday Night Football", away="49ers", home="Chargers",
        facts=["Thu Dec 17", "8:15 PM ET", "Prime Video"],
        hook="Late kickoff, more time to sell squares. Share the board after practice.",
        url_label=HOME, filled=[2, 17, 23, 35, 40, 48, 57, 61, 79, 84, 90, 98])),
    ("dec18-cfp-indiana-byu", "matchup", ["4x5", "16x9", "9x16", "2x3"], dict(
        theme="navy", eyebrow="College Football Playoff · First round", away="Indiana", home="BYU",
        facts=["Fri Dec 18", "8 PM ET", "ESPN"],
        hook="The playoff starts tonight. One board, 100 squares, half the pot to your team.",
        url_label=HOME, filled=[6, 11, 24, 29, 37, 43, 55, 60, 72, 78, 87, 93])),
    ("dec19-cfp-saturday", "program", ["4x5", "16x9", "9x16", "2x3"], dict(
        eyebrow="Saturday, Dec 19 · Times ET", title="Playoff<br>Saturday", count=3,
        rows=CFP_R1[1:], url_label=HOME,
        fine="Run one board per game, or one board on the game your fans care about most.",
        css=LAND_PROGRAM + PIN_PROGRAM + BIGX)),
    ("dec20-snf-lions-vikings", "matchup", ["4x5", "9x16"], dict(
        theme="forest", eyebrow="Sunday Night Football", away="Lions", home="Vikings",
        facts=["Sun Dec 20", "8:20 PM ET", "NBC"],
        hook="Division rivals on a Sunday night. Fill the board before kickoff.",
        url_label=HOME, filled=[8, 15, 21, 34, 39, 50, 56, 66, 71, 83, 91, 97])),
    ("dec21-mnf-patriots-chiefs", "matchup", ["4x5", "16x9", "2x3"], dict(
        theme="paper", eyebrow="Monday Night Football", away="Patriots", home="Chiefs",
        facts=["Mon Dec 21", "8:15 PM ET", "ESPN / ABC"],
        hook="One more weeknight board before Christmas. Half the pot to your team.",
        url_label=HOME, filled=[3, 12, 28, 33, 44, 47, 54, 69, 75, 81, 86, 95])),
    ("dec22-christmas-3-days", "cta", ["4x5", "2x3", "9x16"], dict(
        eyebrow="Christmas football", title="Three days<br><em>to sell squares.</em>", cause="to your team or cause",
        lede="Christmas Eve: Texans at Eagles. Christmas Day: Packers at Bears, Bills at Broncos, Rams at Seahawks.",
        url_label=XMAS)),
    ("dec24-tnf-texans-eagles", "matchup", ["4x5", "16x9", "9x16", "2x3"], dict(
        theme="crimson", eyebrow="Christmas Eve football", away="Texans", home="Eagles",
        facts=["Thu Dec 24", "8:15 PM ET", "Prime Video"],
        hook="The family is already in one room. Put a board on the table.",
        url_label=XMAS, filled=[5, 14, 22, 36, 41, 49, 58, 63, 77, 80, 89, 99])),
    ("dec25-christmas-day", "program", ["4x5", "16x9", "9x16", "2x3"], dict(
        eyebrow="Christmas Day · Times ET", title="Merry<br>Christmas", count=3,
        rows=[("Packers", "Bears", "1 PM · Netflix"), ("Bills", "Broncos", "4:30 PM · Netflix"),
              ("Rams", "Seahawks", "8:15 PM · FOX")], url_label=XMAS,
        fine="Three games, three boards. Half of every pot to the winner, half to your cause.",
        css=LAND_PROGRAM + PIN_PROGRAM + BIGX)),
    ("dec27-snf-jaguars-cowboys", "matchup", ["4x5", "9x16", "16x9"], dict(
        theme="navy", eyebrow="Sunday Night Football", away="Jaguars", home="Cowboys",
        facts=["Sun Dec 27", "8:20 PM ET", "NBC"],
        hook="The holiday break board. Everyone is home, everyone is watching.",
        url_label=HOME, filled=[1, 18, 25, 30, 42, 53, 57, 64, 76, 85, 92, 94])),
    ("dec28-mnf-giants-lions", "matchup", ["4x5", "2x3"], dict(
        theme="forest", eyebrow="Monday Night Football", away="Giants", home="Lions",
        facts=["Mon Dec 28", "8:15 PM ET", "ESPN"],
        hook="Last Monday board of the year. Half the pot to your team.",
        url_label=HOME, filled=[7, 10, 26, 31, 38, 46, 59, 62, 73, 84, 88, 96])),
    ("dec29-quarterfinals", "program", ["4x5", "16x9", "9x16", "2x3"], dict(
        eyebrow="College Football Playoff · Quarterfinals", title="New Year's<br>playoff", count=4,
        rows=[("Utah (2)", "10/7 winner", "Fiesta · Wed 12/30"), ("Notre Dame (3)", "6/11 winner", "Cotton · Fri 1/1"),
              ("Georgia (1)", "8/9 winner", "Peach · Fri 1/1"), ("Wake Forest (4)", "5/12 winner", "Rose · Fri 1/1")],
        url_label=HOME, fine="Four quarterfinals, four boards. Type both schools into the team labels.",
        css=LAND_PROGRAM + PIN_PROGRAM + BIGX)),
    ("dec31-new-year", "cta", ["4x5", "2x3", "9x16", "16x9"], dict(
        eyebrow="New Year's Day", title="Start 2027<br><em>with a board.</em>", cause="to your team or cause",
        lede="Three playoff quarterfinals on New Year's Day. Make a free board tonight and share it before the ball drops.",
        url_label=HOME)),
]
