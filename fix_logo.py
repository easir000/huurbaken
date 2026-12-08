logo_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 60" width="240" height="60">
  <g transform="translate(4,8)">
    <path d="M18 28 L32 14 L46 28 V44 H18 Z" fill="#FFFFFF"/>
    <rect x="27" y="32" width="10" height="12" fill="#E8A838"/>
    <line x1="32" y1="6" x2="32" y2="14" stroke="#E8A838" stroke-width="3" stroke-linecap="round"/>
    <circle cx="32" cy="4" r="3" fill="#E8A838"/>
    <line x1="32" y1="4" x2="26" y2="0" stroke="#E8A838" stroke-width="2" opacity="0.8"/>
    <line x1="32" y1="4" x2="38" y2="0" stroke="#E8A838" stroke-width="2" opacity="0.8"/>
  </g>
  <text x="60" y="40" font-family="Inter, system-ui, sans-serif" font-size="30" font-weight="700" fill="#FFFFFF">Huurbaken</text>
</svg>'''

with open('static/icons/logo.svg', 'w', encoding='utf-8') as f:
    f.write(logo_svg)

print("✅ Logo fixed! Text is now White so it shows up on the dark Navy header.")