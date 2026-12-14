from pathlib import Path

css_path = Path('web/styles.css')
css = css_path.read_text()
# Cool, slightly lifted slate surfaces paired with desaturated sea-glass accents.
# Semantic red error and green success colors are intentionally left unchanged.
palette = {
    '#e8eaf0': '#e5e9e8',
    '#10131b': '#12181c',
    '#151923': '#182024',
    '#1b202c': '#20292d',
    '#282e3b': '#303a3d',
    '#9299aa': '#99a7a7',
    '#a78bfa': '#82b9ad',
    '#8b6cf0': '#669d91',
    '#131720': '#151c20',
    '#c0aaff': '#43796f',
    '#7955dd': '#35645d',
    '#845ce733': '#6ba99b33',
    '#3a334e': '#3a4c4c',
    '#1b1b2a': '#1d2729',
    '#ddd3ff': '#d6e4e0',
    '#7661aa': '#6d9a90',
    '#242033': '#293638',
    '#747d90': '#829190',
    '#2e3442': '#354044',
    '#171c26': '#1b2428',
    '#62527f': '#547f76',
    '#737b8c': '#818f8e',
    '#aeb4c2': '#b2bfbd',
    '#1c212c': '#202a2d',
    '#f0eff7': '#edf0ef',
    '#292e3c': '#303a3d',
    '#8e82ad': '#93aaa4',
    '#3a3150': '#3b4b4b',
    '#1c1926': '#1d2629',
    '#c3b0ff': '#c4dad4',
    '#d3bfff': '#c3dcd5',
    '#a88df0': '#83b9ac',
    '#f0eff5': '#edf0ef',
    '#343044': '#394345',
    '#211e2c': '#222b2e',
    '#c1aaff': '#bdd8d0',
    '#3a4050': '#414b4d',
    '#eee9fb': '#e4ebe9',
    '#736194': '#718982',
    '#222636': '#242e32',
    '#d8caff': '#d3e3df',
    '#b9a2ff': '#bad9d0',
    '#272a38': '#2a3336',
    '#d4c8f5': '#d5e2df',
    '#8f78ca': '#7da89e',
    '#302944': '#2e3c3e',
    '#302a43': '#303a3d',
    '#1b1a27': '#1c2528',
    '#171b25': '#192125',
    '#28203933': '#20352f22',
    '#a98af566': '#82b9ad55',
    '#a98af5': '#82b9ad',
    '#8d93a3': '#929e9d',
    '#b8bdca': '#bdc8c6',
    '#b7bdca': '#bdc8c6',
    '#2b3040': '#333d40',
    '#141923': '#171e22',
    '#9d7df012': '#82b9ad12',
    '#ac91f6': '#43796f',
    '#b9a2f9': '#bbd8d1',
    '#343141': '#394244',
    '#292f3d': '#303a3e',
    '#b7b1c7': '#bfcac7',
    '#b8accf': '#bdcbc8',
    '#b9a9e8': '#bfd5d0',
    '#7958dc': '#35645d',
    '#d2c3ff': '#cbdfd9',
    '#343947': '#394347',
    '#7360a9': '#789b94',
    '#292536': '#303a3d',
    '#191e28': '#1e272b',
    '#191e29': '#1e272b',
    '#2d3340': '#343e41',
    '#333949': '#384246',
    '#343a48': '#394347',
    '#373d4c': '#3c4649',
    '#3a303c': '#3c4241',
}
counts = {}
for old, new in palette.items():
    count = css.lower().count(old)
    if count:
        css = css.replace(old, new)
        counts[old] = count
css_path.write_text(css)

html_path = Path('web/index.html')
html = html_path.read_text()
html = html.replace('content="#10131b"', 'content="#12181c"')
html = html.replace('styles.css?v=20261214-activity-feed-scroll', 'styles.css?v=20261214-calm-slate-theme')
html_path.write_text(html)

print('CSS palette substitutions:')
for old, count in counts.items():
    print(f'  {old} -> {palette[old]} ({count})')
print('Updated HTML theme-color and stylesheet cache key.')
