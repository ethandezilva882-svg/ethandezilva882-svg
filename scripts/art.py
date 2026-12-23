"""Shared ribbed-glass gradient used by every graphic on the profile."""

BG = "#08050d"
CREAM = "#ffe9dc"
ORANGE, RED, PINK, PLUM, NAVY = "#ff9152", "#e0262c", "#c0146c", "#5b1d63", "#141a45"


def art(w, h, blobs, rib=13, rx=14):
    """blobs: (cx, cy, rx, ry, colour) as fractions of width and height."""
    soft = "".join(
        f'<ellipse cx="{x*w:.0f}" cy="{y*h:.0f}" rx="{a*w:.0f}" ry="{b*h:.0f}" fill="{c}"/>'
        for x, y, a, b, c in blobs
    )
    return f'''<defs>
<clipPath id="c"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
<filter id="f" x="-50%" y="-50%" width="200%" height="200%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="{max(18, min(w, h)*0.16):.0f}"/></filter>
<linearGradient id="r"><stop offset="0" stop-color="#000" stop-opacity=".42"/><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#fff" stop-opacity=".09"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
<pattern id="p" width="{rib}" height="{h}" patternUnits="userSpaceOnUse"><rect width="{rib}" height="{h}" fill="url(#r)"/></pattern>
</defs>
<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/><g filter="url(#f)">{soft}</g><rect width="{w}" height="{h}" fill="url(#p)"/></g>'''


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}">{body}</svg>')
