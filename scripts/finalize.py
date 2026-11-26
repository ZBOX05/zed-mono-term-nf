from pathlib import Path
from fontTools.ttLib import TTFont
family = "ZedMonoTerm Nerd Font Mono"
files = sorted(Path("patched").glob("*.ttf"))
assert len(files) == 4, f"Expected four fonts, found {len(files)}"
styles = set()
for path in files:
    font = TTFont(path)
    bold = font["OS/2"].usWeightClass >= 700
    italic = bool(font["head"].macStyle & 2)
    style = ("Bold Italic" if italic else "Bold") if bold else ("Italic" if italic else "Regular")
    assert style not in styles
    styles.add(style)
    names = {1: family, 2: style, 3: family + "-" + style,
             4: family + " " + style, 6: "ZedMonoTermNFM-" + style.replace(" ", ""),
             16: family, 17: style}
    font["name"].names = [n for n in font["name"].names if n.nameID not in names]
    for nid, text in names.items():
        font["name"].setName(text, nid, 3, 1, 0x409)
        font["name"].setName(text, nid, 1, 0, 0)
    cmap = font.getBestCmap()
    metrics = font["hmtx"].metrics
    cell = metrics[cmap[0x20]][0]
    for cp in [*range(0x20, 0x7f), *range(0x2500, 0x2580), 0xe0b0, 0xf015, 0xf120, 0xf0001]:
        assert cp in cmap, f"{path}: missing U+{cp:04X}"
        assert metrics[cmap[cp]][0] == cell, f"{path}: non-cell U+{cp:04X}"
    icons = [cp for cp in cmap if 0xe000 <= cp <= 0xf8ff or 0xf0000 <= cp <= 0xffffd]
    assert len(icons) > 5000
    assert all(metrics[cmap[cp]][0] == cell for cp in icons), "Non-mono icon"
    assert font["post"].isFixedPitch
    output = Path("package") / ("ZedMonoTermNerdFontMono-" + style.replace(" ", "") + ".ttf")
    font.save(output)
    with TTFont(output) as check:
        assert check["name"].getDebugName(1) == family
    print(output, "cell:", cell, "icons:", len(icons))
