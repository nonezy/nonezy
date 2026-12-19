"""Count downloads of published NLMacro AppImages, including prereleases."""
import json
from pathlib import Path
from urllib.request import urlopen

total = stable = beta = 0
page = 1
while True:
    url = f'https://api.github.com/repos/nonezy/NLMacro/releases?per_page=100&page={page}'
    with urlopen(url, timeout=30) as response:
        releases = json.load(response)
    for release in releases:
        for asset in release['assets']:
            if asset['name'].endswith('.AppImage'):
                count = asset['download_count']
                total += count
                if release['prerelease']:
                    beta += count
                else:
                    stable += count
    if len(releases) < 100:
        break
    page += 1
if not total:
    raise RuntimeError('No downloads found, keeping existing badge')
print(f'{stable} stable + {beta} prerelease = {total}')
width = 124 + len(str(total))*7
Path('downloads.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" role="img" aria-label="AppImage downloads: {total}">
<title>NLMacro AppImage downloads: {total} ({stable} stable, {beta} prerelease)</title>
<rect width="{width}" height="20" rx="3" fill="#37865e"/>
<path fill="#555" d="M3 0H114V20H3Q0 20 0 17V3Q0 0 3 0"/>
<g fill="white" text-anchor="middle" font-family="Verdana, sans-serif" font-size="11">
<text x="57" y="14" textLength="103" lengthAdjust="spacingAndGlyphs">AppImage downloads</text>
<text x="{(width+114)/2}" y="14">{total}</text></g></svg>
''')
