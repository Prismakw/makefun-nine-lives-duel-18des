from pathlib import Path
html=Path("index.html").read_text()
assert "Nine Lives Duel" in html
print("Open index.html in a desktop browser to play Nine Lives Duel offline.")
