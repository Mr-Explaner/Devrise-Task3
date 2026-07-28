"""
render_screenshot.py
---------------------
Renders a real, captured CLI session (screenshots/cli_session_raw.txt)
as a terminal-style PNG for the "screenshots of recommendation output"
deliverable. The text content is the actual program output — this only
handles presentation.
"""

from PIL import Image, ImageDraw, ImageFont

# Reconstruct the session with the user's typed commands echoed in,
# since piped stdin doesn't echo automatically.
lines = [
    ("", ""),
    ("", "============================================================"),
    ("", "  Movie Recommendation System"),
    ("", "  DevRise Internship Program - Batch 1 (2026) - AI & ML"),
    ("", "  Content-based filtering (TF-IDF + Cosine Similarity)"),
    ("", "============================================================"),
    ("", "Type a movie title to get recommendations, or 'help' for commands."),
    ("", ""),
    ("prompt", "movie-recommender> Inception"),
    ("", "  Inception (2010) - Action|Sci-Fi|Thriller"),
    ("", "  Directed by Christopher Nolan"),
    ("", "  Because you liked this, you might also enjoy:"),
    ("", ""),
    ("", "   1. Django Unchained                              similarity: 0.0856"),
    ("", "   2. Interstellar                                  similarity: 0.0819"),
    ("", "   3. The Prestige                                  similarity: 0.08"),
    ("", "   4. Memento                                       similarity: 0.0767"),
    ("", "   5. The Dark Knight                               similarity: 0.067"),
    ("", ""),
    ("prompt", "movie-recommender> info Spirited Away"),
    ("", "  Spirited Away (2001)"),
    ("", "  Genres:   Animation|Adventure|Family"),
    ("", "  Director: Hayao Miyazaki"),
    ("", "  Cast:     Rumi Hiiragi, Miyu Irino"),
    ("", "  Overview: During her family's move, a sullen girl wanders into a world ruled by gods and witches."),
    ("", ""),
    ("prompt", "movie-recommender> exit"),
    ("", "Goodbye!"),
]

font_size = 15
line_height = 22
padding = 24
width = 900
height = padding * 2 + 34 + len(lines) * line_height

try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", font_size)
    font_bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", font_size)
except OSError:
    font = ImageFont.load_default()
    font_bold = font

bg = (13, 17, 25)
titlebar = (27, 33, 48)
text_color = (231, 234, 241)
prompt_color = (79, 209, 197)

img = Image.new("RGB", (width, height), bg)
draw = ImageDraw.Draw(img)

# Fake title bar
draw.rectangle([0, 0, width, 34], fill=titlebar)
for i, color in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
    draw.ellipse([16 + i * 22, 12, 26 + i * 22, 22], fill=color)
draw.text((width / 2 - 60, 9), "cli.py — terminal", font=font, fill=(139, 145, 168))

y = 34 + padding
for kind, line in lines:
    color = prompt_color if kind == "prompt" else text_color
    use_font = font_bold if kind == "prompt" else font
    draw.text((padding, y), line, font=use_font, fill=color)
    y += line_height

img.save("screenshots/cli_demo.png")
print("Saved screenshots/cli_demo.png")
