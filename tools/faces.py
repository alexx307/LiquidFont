"""Dessins vectoriels des expressions LiquidFont."""

from glass import glass_face
from svg_shapes import GOLD, INK, ROSE, WHITE, gloss, line, oval, pupil, shape, svg


def heart(x,y):
    return f'<g transform="translate({x} {y})">' + shape(
        "M0 13C-5 9-17 1-14-7Q-10-17 0-9Q10-17 14-7C17 1 5 9 0 13","#e61452"
    ) + oval(-8,-6,3,2,"#ffabbf") + '</g>'


def drop(x,y):
    return f'<g transform="translate({x} {y})">' + shape(
        "M0-15Q-14 3-8 9A10 10 0 0 0 8 9Q14 3 0-15","#0798f5"
    ) + oval(-3,4,3,5,"#a4faff") + '</g>'


def glasses():
    frame = shape("M8 32Q28 27 47 33H53Q72 27 92 32V39L89 40C88 58 61 61 56 48L52 39H48L44 48C39 61 12 58 11 40L8 39Z","#19172e")
    for x in (0,44):
        frame += f'<g transform="translate({x} 0)">'
        frame += shape("M15 35Q29 32 41 36C41 56 15 57 15 35","url(#lf-lens)")
        frame += shape("M22 35L29 34L19 46L17 42ZM32 35H35L23 49L21 48Z","#b4d7ff")
        frame += "</g>"
    return frame


def shining_eye(x):
    return (oval(x,47,14,15,WHITE) + oval(x,46,12,13)
            + oval(x-4,41,5,5,WHITE) + oval(x+5,49,2.7,2.7,WHITE)
            + line(f"M{x-6} 55q6 4 12 0",2,"#b08aff"))


def star_eye(x):
    return (f'<g transform="translate({x} 40)">'
            + shape("M0-17L5-6L17-5L8 3L11 15L0 9L-11 15L-8 3L-17-5L-5-6Z","#ae1460")
            + shape("M0-12L4-4L12-3L0 1L-9 10L-6 2L-12-3L-4-4Z","#ff5888")
            + oval(-4,-3,2,2,WHITE) + "</g>")


def eyes(name):
    if name == "cool":
        return glasses()
    if name == "star-struck":
        return star_eye(30) + star_eye(70)
    if name == "pleading":
        return shining_eye(31)+shining_eye(69)+line("M19 29Q32 29 38 22M62 22Q68 29 81 29",4)
    if name == "sleepy":
        return line("M19 43Q29 56 40 43M59 43Q69 56 80 43",5)
    if name == "kiss":
        return pupil(30,43)+line("M57 44Q67 32 78 43",5)+line("M22 27Q29 22 36 26",3)
    if name == "party":
        return line("M19 46Q29 32 39 46M60 46Q70 32 80 46",6)
    if name in ("happy","grin","sing","joy"):
        return line("M21 45Q31 27 41 45M59 45Q69 27 79 45",6)
    if name in ("laugh","cry","rofl"):
        return line("M23 33L40 42 23 48M77 33L60 42 77 48",6)
    if name in ("wink","tease"):
        return pupil(31,42)+line("M60 45Q69 32 79 45",6)
    if name=="love":
        return heart(30,40)+heart(70,40)
    if name=="dizzy":
        return line("M23 34L38 49M38 34L23 49M62 34L77 49M77 34L62 49",6)
    if name=="empty":
        return oval(32,43,4,5)+oval(68,43,4,5)
    if name.startswith("look-"):
        dx,dy={"look-up":(0,-5),"look-left":(-6,0),"look-right":(6,0)}[name]
        return "".join(oval(x,40,15,15,WHITE)+pupil(x+dx,40+dy) for x in (33,67))
    if name=="unamused":
        return line("M21 41H40M60 41H79",6)+oval(33,44,5,4)+oval(72,44,5,4)
    if name=="angry" or name=="furious":
        return line("M18 29L41 40M82 29L59 40",6)+oval(33,44,6,7)+oval(67,44,6,7)
    if name=="surprised":
        return oval(31,40,8,11)+oval(69,40,8,11)+line("M22 24Q31 16 39 22M61 22Q69 16 78 24",3)
    brows={
        "sad":"M20 33Q31 34 39 25M61 25Q69 34 80 33",
        "annoyed":"M20 29L41 35M61 31L80 31",
        "confused":"M21 29Q30 20 40 27M61 34L80 28",
        "puzzled":"M19 33L39 27M62 29Q75 20 81 30",
        "nervous":"M19 31Q25 23 36 27M57 27Q68 23 73 31",
        "sick":"M21 34L39 30M61 30L79 34",
    }
    return pupil(31,43)+pupil(69,43)+(line(brows[name],4) if name in brows else "")


def mouth(name):
    if name == "cool":
        return line("M28 66Q53 84 73 61",5.5)
    if name == "kiss":
        return line("M42 57C61 55 60 64 48 65C61 66 59 76 41 74",5)
    if name == "party":
        return oval(47,65,8,7)
    if name == "pleading":
        return line("M40 74Q50 65 60 74",4)
    if name == "sleepy":
        return oval(50,69,7,9)+oval(49,74,4,2,ROSE)
    if name == "rofl":
        return (shape("M18 54Q50 62 82 54C73 97 27 97 18 54")
                + shape("M22 55Q50 62 78 55L74 63Q50 69 26 63Z",WHITE)
                + shape("M32 77Q50 61 68 77Q50 92 32 77",ROSE))
    if name in ("happy","joy","love","laugh","kid","star-struck"):
        return (shape("M23 58Q50 63 77 58C72 92 28 92 23 58")
                +shape("M35 76Q50 64 65 76Q50 88 35 76",ROSE)
                +shape("M27 59Q50 63 73 59L70 65Q50 69 30 65Z",WHITE))
    if name=="grin":
        return shape("M19 55Q50 64 81 55C76 93 24 93 19 55")+shape(
            "M24 60Q50 66 76 60C68 85 32 85 24 60",WHITE)+line("M30 69Q50 74 70 69",2,"#edccad")
    if name in ("tongue","tease"):
        return (shape("M24 56Q50 68 76 56C70 82 30 82 24 56")
                +shape("M37 67Q50 63 63 67V74C63 92 37 92 37 74Z",ROSE)
                +line("M50 67V76",3,"#bd285b"))
    if name in ("sad","angry"):
        return line("M30 75Q50 55 70 75",6)
    if name in ("cry","furious"):
        return shape("M28 80Q29 57 50 57Q71 57 72 80Q50 74 28 80")+shape(
            "M35 76Q50 64 65 76Z",ROSE)
    if name=="silent":
        return line("M27 68H73M35 62V74M45 62V74M55 62V74M65 62V74",4)
    if name=="sick":
        return line("M30 70Q35 60 41 69T52 69T63 69T72 69",5)
    if name in ("surprised","sing","dizzy"):
        return oval(50,69,10,13)+oval(50,76,6,3,ROSE)
    if name in ("nervous","nerd"):
        teeth = "M33 62H67Q75 62 75 69T67 76H33Q25 76 25 69T33 62"
        if name=="nerd":
            return shape("M29 60Q50 66 71 60Q50 93 29 60")+shape("M42 64H58V73H42Z",WHITE)+line("M50 64V73",2)
        return shape(teeth,WHITE)+line(teeth,3)+line("M38 63V75M50 63V75M62 63V75",2,"#ac8681")
    if name=="empty":
        return ""
    paths={
        "annoyed":"M40 69L66 65","neutral":"M34 68H66","unamused":"M35 71Q47 64 61 67",
        "confused":"M34 72Q43 60 53 68T68 65","puzzled":"M38 69L60 62",
        "look-left":"M30 67Q39 73 47 67","look-right":"M53 67Q61 73 70 67",
        "look-up":"M40 68H60","wink":"M30 64Q54 84 73 59"
    }
    return line(paths.get(name,"M26 61C36 80 64 80 74 61"),5.5)


def accessories(name):
    if name == "kiss":
        return '<g transform="rotate(-16 75 70)">'+heart(75,70)+"</g>"
    if name == "sleepy":
        return line("M52 22H64L52 34H64M71 6H89L71 24H89",4.5,"#5e52dc")
    if name == "rofl":
        return (drop(13,54)+drop(87,54)
                + oval(7,35,3,4,"#15b6ff")+oval(93,35,3,4,"#15b6ff"))
    if name == "party":
        return (shape("M12 38L18 2L46 23Z","#9536ff")
                + line("M17 16L26 10M15 28L36 17",5,"#ff80c9")
                + oval(18,6,5,5,"#ff365f")
                + shape("M47 61L85 68L81 84L45 69Z","#eb2865")
                + line("M55 64L53 71M67 67L64 75M78 69L74 78",4,"#fcdd66")
                + line("M77 21L84 13M91 46L96 42",5,"#9d54fd")
                + oval(63,12,4,4,"#ff5166")+oval(92,29,4,4,"#4bbaff"))
    if name=="cry":
        return drop(15,62)+drop(85,62)
    if name=="joy":
        return drop(13,54)+drop(87,54)
    if name=="nervous":
        return drop(84,32)
    if name=="nerd":
        return line("M14 30H43V46C43 63 14 63 14 46ZM86 30H57V46C57 63 86 63 86 46ZM43 39Q50 34 57 39M9 34H14M86 34H91",5)
    if name=="kid":
        return line("M51 23C29 8 64-5 62 11Q60 18 53 13",5,"#8d4616")
    if name=="sing":
        return line("M81 31V13L95 9V25",4,"#9f47fa")+oval(77,31,6,5,"#9f47fa")+oval(91,25,6,5,"#9f47fa")
    if name=="furious":
        return line("M74 11Q76 21 66 20M83 11Q82 20 91 19M66 28Q76 27 75 36M91 28Q82 27 83 36",4,WHITE)
    return ""


def surface():
    return """<defs>
    <linearGradient id="lf-lens" x2="0" y2="1">
      <stop stop-color="#5872c1"/><stop offset="1" stop-color="#14102b"/>
    </linearGradient>
    <radialGradient id="lf-blush">
      <stop stop-color="#ff4c54" stop-opacity=".85"/><stop offset="1" stop-color="#ff5465" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="lf-rim">
      <stop offset=".77" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".93" stop-color="#fff" stop-opacity=".19"/>
      <stop offset=".98" stop-color="#fff" stop-opacity=".56"/>
      <stop offset="1" stop-color="#fff" stop-opacity=".16"/>
    </radialGradient></defs>"""


def highlights():
    return (oval(50,50,46,46,"url(#lf-rim)")
            + shape("M12 38C21-2 78-2 88 38Q55 13 12 38","url(#lf-shine)")
            + shape("M17 28Q24 14 42 10Q30 16 26 23Q20 30 17 28",WHITE)
            + oval(15,34,2,3,WHITE,.76)
            + shape("M27 83Q56 99 82 74Q57 105 27 83","#ffffff85")
            + line("M77 79Q82 75 85 69",2,WHITE))


def face(name):
    colors={
        "angry":("#ffdf65","#ff9637","#f34818"),
        "furious":("#ffbc60","#ff533e","#cb1838"),
        "sick":("#fcfc9f","#dad331","#ec9221"),
        "dizzy":("#e7c4ff","#b88aff","#8160eb"),
        "sleepy":("#ffe6a9","#ffad42","#ff7955"),
        "pleading":("#ffef95","#ffbc49","#ed641e"),
        "cry":("#fff9be","#ffcf4f","#f48424"),
    }
    paint = gloss(colors.get(name,GOLD)) + surface()
    base = oval(50,50,46,46,"url(#lf-paint)")
    details = ""
    if name in ("smile","happy","love","wink","kid","tease","grin","kiss","pleading","party"):
        details += oval(20,56,14,10,"url(#lf-blush)") + oval(80,56,14,10,"url(#lf-blush)")
    expression = eyes(name) + mouth(name) + accessories(name)
    if name == "rofl":
        expression = '<g transform="rotate(-23 50 50)">' + expression + "</g>"
    details += expression
    bright = highlights() + details
    return svg(paint+base+bright), svg(paint+bright), glass_face(paint, details)
