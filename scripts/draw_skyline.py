"""Render the daily 3D graph as a compact skyline using its original column heights."""
from pathlib import Path
import xml.etree.ElementTree as ET

GRAPH_DIR = Path(__file__).resolve().parents[1] / "profile-3d-contrib"
source = ET.parse(GRAPH_DIR / "profile-green.svg")
columns = source.findall(".//{*}g/{*}g")
heights = []
for column in columns:
    faces = column.findall("{*}rect")
    if len(faces) == 3 and "skewY(30)" in faces[1].get("transform", ""):
        heights.append(float(faces[1].attrib["height"]))
if not 364 <= len(heights) <= 378 or len(heights) % 7:
    raise ValueError("Expected seven daily columns per week in the upstream calendar")

svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="180" viewBox="0 0 640 180" role="img" aria-labelledby="title desc">
  <title id="title">Contribution skyline</title>
  <desc id="desc">A year of GitHub activity, from older weeks on the left to newer weeks on the right. Taller columns indicate more contributions.</desc>
  <rect width="640" height="180" rx="12" fill="#101a25"/>
  <text x="24" y="37" fill="#f3e9d5" font-family="Georgia,serif" font-size="25">Contribution skyline</text>
  <path d="M24 151h592" stroke="#385264"/>''']
peak = max(heights)
weeks = len(heights) // 7
for day in range(7):
    for week in range(weeks):
        height = heights[week * 7 + day]
        rise = 64 * height / peak
        x = 49 + week * (554 / weeks) - 3 * day
        y = 110 + 4.5 * day - rise
        roof = "#ffd69a" if height == peak else "#a4d5da"
        svg.append(
            f'  <g transform="translate({x:.2f} {y:.2f})">'
            f'<path d="M0 0h9v{rise:.2f}H0z" fill="#487b90"/>'
            f'<path d="M9 0l3 -3v{rise:.2f}l-3 3z" fill="#2d5068"/>'
            f'<path d="M0 0l3 -3h9l-3 3z" fill="{roof}"/></g>'
        )
svg.append('  <g fill="#b5cbd2" font-family="monospace" font-size="13">'
           '<text x="24" y="170">Older</text><text x="616" y="170" text-anchor="end">Recent</text></g>\n</svg>')
(GRAPH_DIR / "skyline.svg").write_text("\n".join(svg) + "\n")
