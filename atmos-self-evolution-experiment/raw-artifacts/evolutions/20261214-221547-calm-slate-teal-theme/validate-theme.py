import colorsys
import re
from pathlib import Path

css = Path('web/styles.css').read_text()
old_css = Path('.atmos/evolutions/20261214-221547-calm-slate-teal-theme/baseline/styles.css').read_text()
html = Path('web/index.html').read_text()

def check(ok, message):
    if not ok:
        raise SystemExit(f'FAIL: {message}')
    print(f'PASS: {message}')

check(css.count('{') == css.count('}'), 'stylesheet braces are balanced')
check(':root' in css and '--accent: #82b9ad;' in css and '--accent-strong: #669d91;' in css,
      'shared accent tokens use muted sea-glass teal')
check('#12181c' in css and '--surface: #182024;' in css and '--surface-raised: #20292d;' in css,
      'base and raised surfaces use the slate palette')
check('#61c58b' in css and '#ffabb5' in css,
      'success and error status colors remain distinct')

# Catch any remaining prominent violet/purple hues in six-digit CSS colors.
remaining = []
for color in sorted(set(x.lower() for x in re.findall(r'#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?', css))):
    if len(color) != 7:
        continue
    rgb = tuple(int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hue, saturation, value = colorsys.rgb_to_hsv(*rgb)
    if 230 <= hue * 360 <= 310 and saturation >= .22 and value > .2:
        remaining.append(color)
check(not remaining, f'no prominent violet/purple hues remain ({remaining})')

activity_rule = re.search(r'\.activity-entries\s*\{[^}]*\}', css, re.S)
old_activity_rule = re.search(r'\.activity-entries\s*\{[^}]*\}', old_css, re.S)
check(activity_rule is not None and old_activity_rule is not None and activity_rule.group() == old_activity_rule.group(),
      'pre-existing activity scroller rule is unchanged')
check('max-height: min(400px, 50vh);' in css and 'overflow-y: auto;' in css,
      'activity scrolling remains confined to its bounded list')
check('<meta name="theme-color" content="#12181c">' in html,
      'browser theme color matches the stylesheet background')
check('styles.css?v=20261214-calm-slate-theme' in html,
      'stylesheet URL cache key is refreshed')


def white_contrast(color):
    rgb = tuple(int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    linear = [value / 12.92 if value <= .04045 else ((value + .055) / 1.055) ** 2.4 for value in rgb]
    luminance = .2126 * linear[0] + .7152 * linear[1] + .0722 * linear[2]
    return 1.05 / (luminance + .05)

check(all(white_contrast(color) >= 4.5 for color in ('#43796f', '#35645d')),
      'white foreground on brand/action gradient stops meets 4.5:1 contrast')
