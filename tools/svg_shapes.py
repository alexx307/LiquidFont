"""Primitives partagées des émojis SVG."""

INK = "#33182b"
ROSE = "#ff5571"
WHITE = "#fff"
GOLD = ("#fff694", "#ffbf18", "#ef6208")


def oval(x, y, rx, ry, fill=INK, opacity=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" opacity="{opacity}"/>'


def shape(d, fill=INK):
    return f'<path d="{d}" fill="{fill}"/>'


def line(d, width=5, color=INK):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def gloss(colors):
    light, mid, dark = colors
    return f"""<defs>
    <radialGradient id="lf-paint" cx=".5" cy=".5" fx=".38" fy=".26" r=".5">
      <stop stop-color="{light}"/><stop offset=".63" stop-color="{mid}"/>
      <stop offset=".94" stop-color="{dark}"/><stop offset="1" stop-color="{mid}"/>
    </radialGradient>
    <linearGradient id="lf-shine" x2="0" y2="1">
      <stop stop-color="white" stop-opacity=".85"/><stop offset="1" stop-color="white" stop-opacity="0"/>
    </linearGradient></defs>"""


def svg(body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + body + '</svg>'


def pupil(x,y):
    return oval(x,y,5.5,8.5) + oval(x-1.6,y-3,1.9,2.4,WHITE)
