"""Render the shared NJ waterfront and Monday puzzle. Run as python -m scripts.harbor."""
from datetime import date, datetime, timedelta
import json
from math import lcm, acos, cos, degrees, pi, radians, tan
from pathlib import Path
from random import Random
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET
from zoneinfo import ZoneInfo

from scripts.draw_desk import draw

NJ = ZoneInfo("America/New_York")
FEED = "https://api.weather.gov/stations/KEWR/observations/latest"
ROOT = "https://github.com/Vivekp088/Vivekp088"
RAW = "https://raw.githubusercontent.com/Vivekp088/Vivekp088/harbor/scene/"
# Small charms on the coffee cup. Their order is shared with the puzzle deck.
CHARMS = [
    ("anchor", "M0-14a3 3 0 1 0 .01 0M0-8V12M-7-4H7M-12 3Q0 21 12 3M-12 3v5M12 3v5"),
    ("paper plane", "M-13-2L13-12 4 12-2 4-13-2M-2 4L13-12"),
    ("star", "M0-13L4-4 14-3 6 4 9 13 0 8-9 13-6 4-14-3-4-4Z"),
    ("heart", "M0 12C-29-7-9-18 0-7C9-18 29-7 0 12Z"),
    ("mountain", "M-14 9L-3-11 2 0 7-6 15 9ZM-7-3L-3 0 0-4"),
    ("sailboat", "M-14 5H14L8 12H-9ZM0 1V-14L11 1ZM-4-9V1H-12Z"),
]


def phase(now):
    # Approximate daylight at Newark latitude and longitude, including DST.
    n = now.timetuple().tm_yday
    decl = radians(23.44 * cos(2*pi*(n-172)/365.25))
    half = degrees(acos(-tan(radians(40.7))*tan(decl)))/15
    noon = 12 + 74.17/15 + now.utcoffset().total_seconds()/3600
    hour = now.hour + now.minute/60
    if abs(hour-noon) < half-0.8:
        return "day"
    if abs(hour-noon) <= half+0.8:
        return "dawn" if hour < noon else "dusk"
    return "night"


def condition(obs, now):
    age = now - datetime.fromisoformat(obs["timestamp"])
    if not timedelta(minutes=-5) <= age <= timedelta(hours=3):
        return "unknown"
    text = (obs.get("textDescription") or "").lower()
    for kind, keys in [
        ("snow", ("snow", "ice pellets", "sleet", "flurr")),
        ("rain", ("rain", "drizzle", "shower", "thunder")),
        ("fog", ("fog", "mist", "haze", "smoke")),
        ("cloud", ("cloud", "overcast")),
        ("clear", ("clear", "fair", "sunny")),
    ]:
        if any(k in text for k in keys):
            return kind
    return "unknown"


def weather(now):
    try:
        req = Request(FEED, headers={"User-Agent": f"Waterfront/1.0 ({ROOT})"})
        with urlopen(req, timeout=15) as response:
            return condition(json.loads(response.read(512000))["properties"], now)
    except (OSError, KeyError, ValueError, TypeError):
        return "unknown"


def render(period, sky, week, light=False, motion=True):
    day = period in ("day", "dawn")
    svg = draw(day, motion)
    if period == "night":
        for old,new in [("#514680","#223765"),("#ed879b","#766899"),("#312d61","#152643"),("#ffe3a1","#e7f6ff")]:
            svg = svg.replace(old,new)
    if period == "dawn":
        svg = svg.replace("#83d5ed","#cbbbea").replace("#ffe5bc","#ffceb4").replace("#649dbe","#8c85ac")
    if light:
        svg = svg.replace("#11162f","#272442").replace("#83d5ed","#aceafa").replace("#121427","#333453")
    outside = []
    if sky in ("cloud","rain","snow","fog"):
        outside.append('<path fill="#596985" opacity=".23" d="M0 0H1080V252H0Z"/>')
        for x,y in [(392,93),(503,129),(710,56),(953,103)]:
            outside.append(f'<path transform="translate({x} {y})" fill="#ccd6e9" opacity=".62" d="M0 0q10-18 34-15q24-40 65-8q30-6 49 23Z"/>')
    if sky == "fog":
        for y in [171,192,220,242,266]:
            outside.append(f'<path stroke="#dfefff" opacity=".45" stroke-width="17" d="M0 {y}h1080"/>')
    if sky in ("rain","snow"):
        rng = Random(91)
        if motion:
            outside.append('<style>@media(prefers-reduced-motion:no-preference){.fall{animation:fall 4.6s linear both}@keyframes fall{from{transform:translate(16px,-60px)}}}</style>')
        outside.append('<g class="fall" stroke="#f5fbff" stroke-linecap="round" opacity=".74">')
        for _ in range(205):
            x,y = rng.randrange(1080),rng.randrange(335)
            if x < 417 and y < 231:
                continue
            line = 'l-3 10' if sky == "rain" else 'h.1'
            width = 1.6 if sky == "rain" else rng.choice([3,4,6])
            outside.append(f'<path stroke-width="{width}" d="M{x} {y}{line}"/>')
        outside.append('</g>')
    marker = '<g class="boat">'
    assert marker in svg
    svg = svg.replace(marker, ''.join(outside)+marker)
    name,path = CHARMS[week % len(CHARMS)]
    charm = f'<path transform="translate(597 281)" d="{path}" stroke="#522c41" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    svg = svg.replace('</g></svg>',charm+'</g></svg>').replace('</title>',f' · {period} · {sky} · {name}</title>')
    ET.fromstring(svg)
    return svg


def puzzle(week):
    rng = Random(week)
    a,b,c = rng.sample(range(1,10),3)
    hour = rng.randint(10,19)
    words = rng.choice([("Amber","Reef","Cedar"),("Bay","Oak","Wave"),("Ship","Eel","Ash"),("Fog","Island","Net"),("Tide","Anchor","Gull")])
    code = "".join(word[0] for word in words)
    deck = [
        ("The locked locker", f"The key has three digits. The first is {a}. The other two are {b} and {c}, smaller one first. The keypad reads from right to left. What do you type?", f"{max(b,c)}{min(b,c)}{a}", "Sort the last two digits, then reverse the whole code."),
        ("A postcard in pieces", f"The ferry radio received three fragments in this order. Sort by packet number, then read the first letter of each word.\n\n- {hour+2} · {words[2]}\n- {hour} · {words[0]}\n- {hour+1} · {words[1]}", code, "The numbers give the order. Read the initials from the lowest number up."),
        ("The light on the pier", f"Four lamps are worth 8, 4, 2 and 1 from left to right. Add the lit lamps to find your berth.\n\n**{' · '.join('on' if bit=='1' else 'off' for bit in format(a+4,'04b'))}**", str(a+4), "Each lamp is one binary digit. An unlit lamp adds zero."),
        ("The missing minute", f"The harbor clock runs {a} minutes fast. A photo shows the ferry leaving at {hour}:0{a-1}. What time did it leave?", f"{hour-1}:59", "Subtract the extra minutes and cross back into the previous hour."),
        ("Two radios", f"One radio beeps every {a} minutes and the other every {b} minutes. They beep together now. How many minutes until they do that again?", str(lcm(a,b)), "Find the smallest positive multiple the two periods share."),
        ("The swapped labels", f"Crates {a}, {b} and {c} start in that order. Swap the first two, then the last two. Which crate ends up in the middle?", str(c), f"After both swaps the order is {b}, {c}, {a}."),
    ]
    index = week % len(deck)
    title,question,answer,hint = deck[index]
    return f"""# {title}

{question}

<details>
<summary>Check your answer</summary>

**{answer}** · {hint}

</details>

<details>
<summary>One more thing to find</summary>

Look closely at the coffee cup on the desk. This week’s symbol is the **{CHARMS[index][0]}**.

</details>

[Play Last Ferry]({ROOT}/blob/main/ferry/README.md) · [Return to the desk](https://github.com/Vivekp088)

<sub>New puzzle on Mondays · New Jersey time · [Weather from the National Weather Service](https://www.weather.gov/)</sub>
"""


def publish(out, now, sky):
    out.mkdir(parents=True,exist_ok=True)
    week = (now.date() - date(2026,12,28)).days // 7
    period = phase(now)
    print(period, sky, CHARMS[week % len(CHARMS)][0])
    for suffix in ("","-day","-still"):
        data = render(period, sky, week, suffix=="-day", suffix!="-still")
        (out/f"console{suffix}.svg").write_text(data)
    (out/"README.md").write_text(puzzle(week))


if __name__ == "__main__":
    now = datetime.now(NJ)
    publish(Path("scene"), now, weather(now))
