"""Réactions LiquidFont et détails conservés dans les finitions en verre."""

from glass import glass_reaction
from svg_shapes import GOLD, INK, WHITE, gloss, line, oval, pupil, shape, svg

RED = ("#ff9bba","#ff3164","#bd053e")
BLUE = ("#b1fdff","#45bbff","#4957ef")
PEARL = ("#fff","#edefff","#afa6f0")
VIOLET = ("#efbfff","#b485ff","#764be4")
PAINT = "url(#lf-paint)"


def reaction(name):
    colors = GOLD
    details = ""
    if name in ("heart","heart-broken"):
        colors = RED
        body = shape("M50 92C43 86 4 63 4 33C4 7 34 1 50 22C66 1 96 7 96 33C96 63 57 86 50 92",PAINT)
        details = line("M14 34Q16 19 30 19",6,WHITE)+oval(80,24,5,4,WHITE,.6)
        details += shape("M9 34C8 12 35 4 47 25Q27 20 9 34M53 25Q74 2 91 31Q68 19 53 25", "url(#lf-shine)")
        details += shape("M50 87Q79 63 88 47Q82 68 50 87","#ffb5ce")
        if name=="heart-broken":
            details += shape("M50 19L37 49L52 51L43 72L59 47L48 44L57 16Z","#661438")
    elif name=="fire":
        colors=("#ffdb38","#ff772a","#ed233b")
        body=shape("M45 3C65 13 71 30 68 45Q79 39 80 29C110 80 65 103 34 93C3 84 1 54 28 30Q24 46 34 48C31 33 49 23 45 3",PAINT)
        details=shape("M44 94Q22 81 37 58L43 69Q56 55 53 39C76 62 76 86 55 94Z","#fff17a")
        details+=line("M19 58Q15 69 24 78",4,WHITE)
    elif name=="skull":
        colors=PEARL
        body=shape("M25 72C-10 65 2 4 50 4S110 65 75 72V84Q75 94 65 94H35Q25 94 25 84Z",PAINT)
        details=oval(31,48,13,14)+oval(69,48,13,14)+shape("M50 58L43 70H57Z")+line("M42 83V94M58 83V94",5)
    elif name=="ghost":
        colors=PEARL
        body=shape("M10 86V43A40 39 0 0 1 90 43V86Q90 100 76 88L68 81Q50 107 32 81L24 88Q10 100 10 86",PAINT)
        details=pupil(33,39)+pupil(67,39)+oval(50,62,11,13)+oval(50,69,7,4,"#ff5571")
    elif name=="gem":
        colors=BLUE
        body=shape("M5 38L24 12H76L95 38L50 92Z",PAINT)
        body+=shape("M6 38H32L50 90Z","#4046be")+shape("M68 38H94L50 90Z","#7936dc")
        body+=shape("M32 38L50 13L68 38Z","#c5faff")+shape("M24 13H50L32 38Z","#6491ff")
        details=line("M6 38H94M24 13L32 38L50 13L68 38L76 13M32 38L50 90L68 38",3,WHITE)
    elif name=="crown":
        body=shape("M6 24L31 43L50 12L69 43L94 24L84 83H16Z",PAINT)
        body+="".join(oval(x,y,6,6,PAINT) for x,y in [(7,24),(50,12),(93,24)])
        details=line("M17 72H83",4,WHITE)+shape("M50 41L60 54L50 67L40 54Z","#ff3868")
    elif name in ("star","sparkles","bolt"):
        if name=="star":
            body=shape("M45 9Q50-1 55 9L67 32L92 36Q101 38 94 45L75 63L79 87Q81 97 71 92L50 81L29 92Q19 97 21 87L25 63L6 45Q-1 38 8 36L33 32Z",PAINT)
            details=line("M42 30L49 16",5,WHITE)+pupil(36,50)+pupil(64,50)+line("M41 63Q50 73 59 63",4)
        elif name=="sparkles":
            body=shape("M40 11Q46 51 77 55Q46 59 40 97Q36 59 3 55Q36 51 40 11M76 1Q79 20 97 23Q79 26 76 45Q73 26 55 23Q73 20 76 1M81 63Q84 76 97 79Q84 82 81 95Q78 82 65 79Q78 76 81 63",PAINT)
            details=oval(40,55,4,9,WHITE)
        else:
            body=shape("M62 4L11 58H44L34 96L89 38H55Z",PAINT)
            details=line("M29 49L48 29",5,WHITE)
    elif name=="balloon":
        colors=RED
        body=shape("M50 72C12 63 2 4 50 4S88 63 50 72L57 80H43Z",PAINT)+line("M50 80Q58 87 49 97",3,"#a398c0")
        body+=shape("M20 32C24 3 68 0 75 29Q44 13 20 32","url(#lf-shine)")
        details=line("M26 32Q28 19 41 16",6,WHITE)
    elif name=="poo":
        colors=("#ffbf7e","#b76537","#6e321f")
        body=shape("M20 92Q-7 87 15 65Q5 48 30 43Q19 28 45 23Q51 17 42 5Q70 7 68 29Q88 30 79 49Q98 52 85 67Q107 89 78 92Z",PAINT)
        details=oval(33,54,12,13,WHITE)+oval(67,54,12,13,WHITE)+pupil(34,54)+pupil(66,54)+shape("M32 72Q50 96 68 72Z",WHITE)
    elif name=="alien":
        colors=VIOLET
        body=shape("M50 96C-9 68-7 4 50 4S109 68 50 96",PAINT)
        details=shape("M15 37Q41 38 43 63Q20 64 15 37M85 37Q59 38 57 63Q80 64 85 37")
        details+=oval(26,46,3,3,WHITE)+oval(69,46,3,3,WHITE)+line("M43 76H57",4)
    elif name=="peace":
        colors=VIOLET
        body=line("M50 10A40 40 0 1 0 50 90A40 40 0 1 0 50 10M50 10V90M18 74L50 47L82 74",11,PAINT)
        details=line("M19 25Q29 11 43 10",3,WHITE)
    elif name=="confetti":
        body=shape("M6 94L30 26L74 70Z",PAINT)
        details=oval(52,48,16,16,"#ad3bd3")+line("M25 46L54 75M17 67L33 83",7,"#ff3e80")
        details+=line("M51 46Q68 14 48 17T55 4M64 46Q85 32 88 47",6,"#ff5679")
        details+=oval(83,18,8,8,"#59bcff")+oval(88,65,6,6,"#ffc528")
        body+=details
    else:
        body,details=hand(name)
    paint = gloss(colors)
    overlay = svg(paint+details) if "url(#lf-shine)" in details else svg(details)
    return svg(paint+body+details), overlay, glass_reaction(paint, body, details)


def hand(name):
    crease="#b95415"
    if name in ("thumb-up","thumb-down"):
        body=shape("M27 86H14Q7 86 7 79V47Q7 40 14 40H27ZM33 40Q50 28 50 10Q54 0 63 10Q71 19 62 37H83Q97 37 92 52L84 79Q81 90 66 90L33 85Z",PAINT)
        details=line("M76 51H91M74 64H87M72 77H84",3,crease)+line("M56 13Q60 18 56 24",4,WHITE)
        if name=="thumb-down":
            turn='<g transform="rotate(180 50 50)">'
            return turn+body+"</g>",turn+details+"</g>"
        return body,details
    if name=="victory":
        body=shape("M28 52L14 17C10 6 25 1 30 13L47 45L59 10C63-1 78 4 74 16L64 45Q76 40 78 55Q92 54 86 72Q75 103 40 93Q16 86 13 63Q12 51 28 52",PAINT)
        details=line("M26 53Q60 53 53 65Q49 70 35 67M47 69Q37 74 39 82M64 46Q50 66 69 66L78 54M69 66Q68 79 82 73",4,crease)
    elif name=="hand-love":
        body=shape("M22 74L5 56Q2 42 17 49L29 56L20 13Q22 0 34 9L44 43Q51 36 58 45Q65 40 71 48L81 23Q92 15 95 27L82 75Q74 97 54 95Q32 95 22 74",PAINT)
        details=line("M43 43V57Q50 69 57 57V45M57 57Q63 70 70 59L72 48M34 57Q57 63 43 79",4,crease)
    elif name=="hand-stop":
        body=shape("M25 80L6 51Q6 38 18 44L27 54L21 19Q25 8 34 17L40 43L39 10Q45 0 52 9L54 42L59 14Q67 5 73 17L68 48L79 30Q90 24 92 36L79 77Q65 109 25 80",PAINT)
        details=line("M32 55Q54 56 53 77M53 63Q60 56 70 56",4,crease)
    else:
        raise ValueError(name)
    return body,details
