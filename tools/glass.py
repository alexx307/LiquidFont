"""Reflets fixes pour les émojis en verre transparent."""

from svg_shapes import svg, oval, shape, line, WHITE, INK

MATERIAL = """<defs>
  <linearGradient id="lf-silver" x1=".2" y1="0" x2=".7" y2="1">
    <stop stop-color="#fff" stop-opacity=".85"/>
    <stop offset=".18" stop-color="#bbdeff" stop-opacity=".4"/>
    <stop offset=".43" stop-color="#a6baff" stop-opacity=".28"/>
    <stop offset=".66" stop-color="#cec4ff" stop-opacity=".22"/>
    <stop offset=".9" stop-color="#8ecfff" stop-opacity=".54"/>
    <stop offset="1" stop-color="#fff" stop-opacity=".95"/>
  </linearGradient>
  <filter id="lf-outline" x="-25%" y="-25%" width="150%" height="150%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="1.25" result="blur"/>
    <feComponentTransfer in="blur" result="edge"><feFuncA type="linear" slope="2.8"/></feComponentTransfer>
    <feFlood flood-color="#effaff" flood-opacity=".86" result="light"/>
    <feComposite in="light" in2="edge" operator="in"/>
    <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <linearGradient id="lf-ink" x2=".25" y2="1">
    <stop stop-color="#b5caff"/>
    <stop offset=".26" stop-color="#373353"/>
    <stop offset=".6" stop-color="#17122d"/>
    <stop offset="1" stop-color="#544681"/>
  </linearGradient>
  <linearGradient id="lf-reflection" x1=".3" y1="0" x2=".58" y2="1">
    <stop stop-color="white" stop-opacity=".95"/>
    <stop offset=".42" stop-color="white" stop-opacity=".32"/>
    <stop offset="1" stop-color="#dcdcff" stop-opacity=".04"/>
  </linearGradient>
</defs>"""

RIM = """<defs>
  <radialGradient id="lf-edge">
    <stop offset=".57" stop-color="#a8ccff" stop-opacity="0"/>
    <stop offset=".79" stop-color="#6441b3" stop-opacity=".16"/>
    <stop offset=".865" stop-color="#171139" stop-opacity=".55"/>
    <stop offset=".905" stop-color="#7b86fc" stop-opacity=".66"/>
    <stop offset=".944" stop-color="#bfedff" stop-opacity=".88"/>
    <stop offset=".97" stop-color="#fff" stop-opacity=".95"/>
    <stop offset="1" stop-color="#897ac7" stop-opacity=".7"/>
  </radialGradient>
  <linearGradient id="lf-caustic" x2=".9" y2=".3">
    <stop stop-color="#ffadf6" stop-opacity=".1"/>
    <stop offset=".4" stop-color="#dfaaff" stop-opacity=".8"/>
    <stop offset=".72" stop-color="#eaffff"/>
    <stop offset="1" stop-color="#65bfff" stop-opacity=".1"/>
  </linearGradient>
</defs>"""

BEVEL = """<defs>
  <filter id="lf-bevel" color-interpolation-filters="sRGB">
    <feGaussianBlur in="SourceAlpha" stdDeviation="2.1" result="height"/>
    <feSpecularLighting in="height" surfaceScale="7" specularConstant="1.8"
      specularExponent="31" lighting-color="#fff" result="top">
      <feDistantLight azimuth="235" elevation="38"/>
    </feSpecularLighting>
    <feSpecularLighting in="height" surfaceScale="7" specularConstant="1.5"
      specularExponent="31" lighting-color="#b7eaff" result="bottom">
      <feDistantLight azimuth="55" elevation="33"/>
    </feSpecularLighting>
    <feMerge><feMergeNode in="top"/><feMergeNode in="bottom"/></feMerge>
    <feComposite in2="SourceAlpha" operator="in"/>
  </filter>
</defs>"""


def polished(details):
    ink = details.replace(INK, "url(#lf-ink)")
    return '<g filter="url(#lf-outline)">' + ink + '</g>'


def glass_face(paint, features):
    body = oval(50, 50, 46, 46, "url(#lf-silver)")
    body += oval(50, 50, 46, 46, "url(#lf-edge)")
    body += shape("M10 55C4 16 53-9 82 25C58 17 51 49 10 55", "url(#lf-reflection)")
    body += shape("M19 74C37 95 78 87 90 50C89 93 40 104 19 74", "url(#lf-caustic)")
    body += shape("M12 63Q18 82 42 88Q18 86 12 63", "#ffcbffbf")
    body += shape("M13 40C15 21 38 7 52 11C39 15 30 18 23 30Q17 41 13 40", WHITE)
    body += oval(13, 46, 1.8, 3.2, WHITE, .87)
    body += line("M68 13Q77 17 83 26", 1.9, WHITE)
    body += line("M67 89Q84 82 90 66", 2.4, WHITE)
    return svg(paint + MATERIAL + RIM + body + polished(features))


def glass_reaction(paint, body, details):
    tint = body.replace("url(#lf-paint)", "url(#lf-silver)")
    sheen = '<g filter="url(#lf-bevel)">' + body + '</g>'
    silhouette = '<mask id="lf-cut" mask-type="alpha">' + body + '</mask>'
    reflection = shape("M0 0H100V19C64 14 43 57 0 52Z", "url(#lf-reflection)")
    reflection += shape("M17 95Q66 90 91 45Q84 88 17 95", "#bfeaff45")
    reflection = '<g mask="url(#lf-cut)">' + reflection + '</g>'
    return svg(paint + MATERIAL + BEVEL + silhouette + tint + sheen + reflection + polished(details))
