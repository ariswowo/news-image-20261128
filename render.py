"""Draw the front page for Saturday 28 November 2026 (news-image-20261128).

A dense newspaper front page ("THE WORLD") with 40 verified stories
from 28 November 2026: one lead story (Spain's snap election) plus
four columns flowing through WORLD, POLITICS, ECONOMY, TECH & SCIENCE
and SPORT & CULTURE.

Deterministic: fixed fonts, fixed text, no clock, no network, no
randomness. Two runs write byte-identical PNGs.

Run:  python3 render.py        -> writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
PAPER = (253, 252, 248)
INK = (17, 17, 17)
BODY = (48, 46, 42)
MUTED = (96, 93, 86)
RULE = (190, 186, 176)
ACCENT = (139, 0, 0)

FONTS = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = os.path.join(FONTS, "DejaVuSerif-Bold.ttf")
SANS_BOLD = os.path.join(FONTS, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONTS, "DejaVuSans.ttf")

MARGIN = 30
TEXT_W = PAGE_W - 2 * MARGIN  # 964
N_COLS = 4
GUTTER = 14
COL_W = (TEXT_W - (N_COLS - 1) * GUTTER) // N_COLS  # 230
COLS_TOP = 296
COLS_BOTTOM = 990

# Every summary is one sentence of at most ~82 characters, so it fits
# two lines at 10 px in a 230 px column. All 40 stories were verified
# against reporting published on 28 November 2026; see NEWS.md.
LEAD_HEADLINE = "Spain votes in snap election"
LEAD_STANDFIRST = (
    "Spaniards vote on Sunday in a snap election; polls put the right "
    "ahead and Vox may enter national government for the first time "
    "since the Franco era."
)

SECTIONS = [
    ("WORLD", [
        ("Houthis and Saudi Arabia trade attacks",
         "Saudi Arabia intercepted a cruise missile aimed at Riyadh; "
         "Houthis claimed hits."),
        ("Blast beside Afghan school kills 10 students",
         "An explosion beside a school in Kunar killed 10 students "
         "and wounded about 110."),
        ("Myanmar airstrikes kill dozens at wedding venue",
         "Myanmar airstrikes killed dozens of civilians, about 20 of "
         "them at a wedding."),
        ("Russia says it downed 1,246 Ukrainian drones",
         "Russia said it downed 1,246 Ukrainian drones overnight; "
         "nine people were killed."),
        ("Israeli strike kills two MSF guards in Gaza",
         "An Israeli strike killed two guards outside a Doctors "
         "Without Borders clinic."),
        ("Greek islands see hundreds of migrants; two die",
         "Hundreds of migrants reached Crete and Gavdos in 48 hours; "
         "two died, 41 rescued."),
        ("Magnitude 5 earthquake hits Los Angeles coast",
         "A magnitude 5 quake struck off the Los Angeles coast, the "
         "largest there in 12 years."),
        ("Eight killed in Peruvian helicopter crash",
         "Eight soldiers died in a helicopter crash in a remote "
         "Amazon valley of drug labs."),
        ("Tanker capsizes off Ibiza carrying diesel",
         "A tanker with 7,000 tonnes of diesel capsized off Ibiza; "
         "its fuel tanks are intact."),
        ("Storms flood Australia's east coast",
         "Severe storms deluged Australia's east coast, flooding "
         "roads with damaging winds."),
        ("El Niño rains flood cities in Peru and Ecuador",
         "Heavy El Niño rains flooded cities in Peru and Ecuador; 34 "
         "have died in Ecuador."),
        ("Uganda to pull troops from Lubero in DR Congo",
         "Uganda's army said it will withdraw from Lubero in North "
         "Kivu after a militia row."),
        ("US blockade pushes Chinese refiners from Iranian oil",
         "The US naval blockade forced Chinese refiners to switch "
         "from Iranian crude to Iraq."),
    ]),
    ("POLITICS", [
        ("Netanyahu offers rotating premiership to Eisenkot",
         "Netanyahu said he would let rival Gadi Eisenkot serve "
         "first as prime minister."),
        ("Taiwan opposition holds Taipei, ruling party gains seats",
         "KMT's Chiang Wan-an won re-election in Taipei; the DPP "
         "nearly doubled its local areas."),
        ("Labor loses Victoria after 12 years",
         "The Coalition ended 12 years of Labor rule in Victoria; "
         "Jess Wilson will be premier."),
        ("Tribunal rejects Argentina's Falklands oil bid",
         "The sea tribunal rejected Argentina's bid to halt "
         "Falklands oil drilling by 18-3."),
        ("Zelensky calls Trump-Putin friendship 'strange'",
         "Zelensky told the BBC the Trump-Putin friendship is "
         "strange and faulted Washington."),
        ("Tirana protests turn violent",
         "Thousands demanded Albania's premier resign; police used "
         "tear gas and injured 30."),
        ("Turkey detains journalists in Halk TV probe",
         "Authorities detained nine people in a third wave of the "
         "Halk TV probe; 12 were sought."),
        ("India revives bill on seats and women's quota",
         "Modi's government revived a bill to add seats and "
         "fast-track the women's quota."),
        ("Guinea-Bissau junta delays elections to 2028",
         "Military leaders delayed elections two years, breaking a "
         "promise of civilian rule."),
    ]),
    ("ECONOMY", [
        ("UK energy bills to rise 26% in January",
         "UK energy bills will rise 26% in January on fuel costs "
         "linked to the Iran war."),
        ("S&P cuts France outlook to negative",
         "S&P kept France's A+ rating but cut its outlook to "
         "negative, warning of a downgrade."),
        ("Hernández de Cos set to lead the ECB",
         "Spain's Pablo Hernández de Cos is said to be set to head "
         "the European Central Bank."),
        ("UK net migration falls to 77,000",
         "UK net migration dropped to 77,000, down 60% in a year, "
         "its lowest in about 30 years."),
        ("Lula picks banker Trabuco as finance minister",
         "Lula named ex-Bradesco chief Luiz Carlos Trabuco as "
         "finance minister to calm markets."),
        ("North Korean hackers launder $6.3bn crypto haul",
         "US authorities blamed North Korean hackers for a $6.3bn "
         "crypto theft on 29 October."),
        ("Argentina passes law banning gambling ads",
         "Argentina's Senate passed a law regulating online betting "
         "and banning gambling ads."),
    ]),
    ("TECH & SCIENCE", [
        ("Uganda starts Africa's first mRNA Ebola vaccine trial",
         "Uganda began a trial of an mRNA vaccine against Bundibugyo "
         "Ebola with Moderna."),
        ("WHO says measles progress has stalled",
         "Measles deaths hit a historic low, but millions of "
         "children missed their shots."),
        ("UK pensions department confirms cyber-attack",
         "The UK pensions department confirmed a cyber-attack "
         "attempt; services went offline."),
        ("US Air Force cloud platform reportedly hacked",
         "Reuters reported an intrusion at Cloud One, the US Air "
         "Force's cloud platform."),
        ("Event Horizon Telescope images black hole jet",
         "The Event Horizon Telescope imaged a black hole jet's "
         "dynamics in extreme detail."),
        ("NASA probes photograph Earth en route to Mars",
         "NASA's twin Escapade probes photographed Earth from "
         "62,000 km away en route to Mars."),
    ]),
    ("SPORT & CULTURE", [
        ("Palmeiras wins fourth Copa Libertadores title",
         "Palmeiras beat Estudiantes 1-0 in the final to win the "
         "South American club title."),
        ("Malinin sets short program world record",
         "Ilia Malinin scored 114.81 at the NHK Trophy, beating "
         "Nathan Chen's 113.97."),
        ("Russell takes pole for Qatar Grand Prix",
         "Russell took pole ahead of teammate Antonelli; Norris "
         "qualified third."),
        ("Alavés beats Real Madrid 2-1 in La Liga",
         "Deportivo Alavés beat Real Madrid 2-1 at home, ending "
         "Madrid's 10-game winning run."),
    ]),
]

N_STORIES = 1 + sum(len(items) for _, items in SECTIONS)


def wrap_text(draw, text, font, width):
    """Split text into lines of whole words fitting `width` pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block_height(draw, headline, summary, f_head, f_sum):
    """Pixel height of one story block, plus its wrapped lines."""
    head_lines = wrap_text(draw, headline, f_head, COL_W)
    sum_lines = wrap_text(draw, summary, f_sum, COL_W)
    height = len(head_lines) * 16 + len(sum_lines) * 13 + 6
    return height, head_lines, sum_lines


def paint_header(draw, x, y, name, font):
    """A black section header bar; returns the y after it."""
    draw.rectangle([x, y, x + COL_W - 1, y + 19], fill=INK)
    draw.text((x + 7, y + 3), name, font=font, fill=PAPER)
    return y + 26


def main():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(page)

    f_masthead = ImageFont.truetype(SERIF_BOLD, 64)
    f_dateline = ImageFont.truetype(SANS_BOLD, 12)
    f_kicker = ImageFont.truetype(SANS_BOLD, 12)
    f_lead_head = ImageFont.truetype(SERIF_BOLD, 46)
    f_standfirst = ImageFont.truetype(SANS, 15)
    f_section = ImageFont.truetype(SANS_BOLD, 12)
    f_headline = ImageFont.truetype(SANS_BOLD, 13)
    f_summary = ImageFont.truetype(SANS, 10)
    f_footer = ImageFont.truetype(SANS, 10)

    # --- Masthead --------------------------------------------------
    title = "THE WORLD"
    title_w = d.textlength(title, font=f_masthead)
    d.text(((PAGE_W - title_w) / 2, 18), title, font=f_masthead, fill=INK)
    d.line([(MARGIN, 96), (PAGE_W - MARGIN, 96)], fill=INK, width=2)
    d.line([(MARGIN, 100), (PAGE_W - MARGIN, 100)], fill=INK, width=1)

    # --- Dateline --------------------------------------------------
    left = "SATURDAY, 28 NOVEMBER 2026"
    right = "%d STORIES \u2022 AROUND THE WORLD" % N_STORIES
    d.text((MARGIN, 110), left, font=f_dateline, fill=INK)
    right_w = d.textlength(right, font=f_dateline)
    d.text((PAGE_W - MARGIN - right_w, 110), right, font=f_dateline,
           fill=INK)
    d.line([(MARGIN, 132), (PAGE_W - MARGIN, 132)], fill=RULE, width=1)

    # --- Lead story ------------------------------------------------
    d.text((MARGIN, 144), "SPAIN \u2014 THE LEAD STORY",
           font=f_kicker, fill=ACCENT)
    d.text((MARGIN, 162), LEAD_HEADLINE, font=f_lead_head, fill=INK)
    y = 220
    for line in wrap_text(d, LEAD_STANDFIRST, f_standfirst, TEXT_W):
        d.text((MARGIN, y), line, font=f_standfirst, fill=BODY)
        y += 20
    d.line([(MARGIN, 284), (PAGE_W - MARGIN, 284)], fill=INK, width=2)

    # --- Column rules ----------------------------------------------
    for i in range(1, N_COLS):
        x = MARGIN + i * COL_W + (i - 1) * GUTTER + GUTTER // 2
        d.line([(x, COLS_TOP), (x, COLS_BOTTOM)], fill=RULE, width=1)

    # --- Columns: sections flow across them -----------------------
    col = 0
    y = COLS_TOP
    for name, stories in SECTIONS:
        # A section header moves to a fresh column when it cannot fit
        # there together with at least the first story.
        first_h, _, _ = block_height(d, stories[0][0], stories[0][1],
                                     f_headline, f_summary)
        if y + 26 + first_h > COLS_BOTTOM:
            col += 1
            if col >= N_COLS:
                raise SystemExit("OVERFLOW: out of columns at section "
                                 + name)
            y = COLS_TOP
        x = MARGIN + col * (COL_W + GUTTER)
        y = paint_header(d, x, y, name, f_section)
        for headline, summary in stories:
            h, head_lines, sum_lines = block_height(
                d, headline, summary, f_headline, f_summary)
            if y + h > COLS_BOTTOM:
                col += 1
                if col >= N_COLS:
                    raise SystemExit("OVERFLOW: out of columns at story "
                                     + headline)
                y = COLS_TOP
                x = MARGIN + col * (COL_W + GUTTER)
                y = paint_header(d, x, y, name, f_section)
            yy = y
            for line in head_lines:
                d.text((x, yy), line, font=f_headline, fill=INK)
                yy += 16
            for line in sum_lines:
                d.text((x, yy), line, font=f_summary, fill=BODY)
                yy += 13
            y = yy + 6

    # --- Footer ----------------------------------------------------
    d.line([(MARGIN, 998), (PAGE_W - MARGIN, 998)], fill=RULE, width=1)
    footer = ("THE WORLD \u2022 Saturday, 28 November 2026 \u2022 Every "
              "story on this page was verified against reporting "
              "published on 28 November 2026.")
    footer_w = d.textlength(footer, font=f_footer)
    d.text(((PAGE_W - footer_w) / 2, 1006), footer, font=f_footer,
           fill=MUTED)

    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    page.save(out, "PNG", optimize=True)
    print("wrote %s (%d bytes, %d stories)"
          % (out, os.path.getsize(out), N_STORIES))


if __name__ == "__main__":
    main()
