from pathlib import Path

# Read ASCII face
ascii_face = Path("ascii_face.txt").read_text(encoding="utf-8")

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "text": "#c9d1d9",
        "accent": "#3fb950",
        "panel": "#161b22"
    },
    "light": {
        "bg": "#ffffff",
        "text": "#24292f",
        "accent": "#1a7f37",
        "panel": "#f6f8fa"
    }
}

for mode, t in THEMES.items():

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="1200"
     height="500"
     viewBox="0 0 1200 500">

    <rect width="100%" height="100%" fill="{t['bg']}"/>

    <rect x="20" y="20" width="1160" height="460"
          rx="15"
          fill="{t['panel']}"
          stroke="{t['accent']}"
          stroke-width="2"/>

    <!-- ASCII FACE -->
    <text x="35"
          y="50"
          font-family="Consolas, monospace"
          font-size="4.8"
          fill="{t['text']}"
          xml:space="preserve">
{ascii_face}
    </text>

    <!-- RIGHT PANEL -->
    <text x="620"
          y="70"
          font-family="Consolas, monospace"
          font-size="24"
          fill="{t['accent']}">
chaitanya@soc
    </text>

    <text x="620"
          y="95"
          font-family="Consolas, monospace"
          font-size="18"
          fill="{t['text']}">
-------------------------------------
    </text>

    <text x="620" y="140" font-size="18"
          font-family="Consolas"
          fill="{t['text']}">
Role .......... SOC Analyst
    </text>

    <text x="620" y="175" font-size="18"
          font-family="Consolas"
          fill="{t['text']}">
Focus ......... Detection Engineering
    </text>

    <text x="620" y="210" font-size="18"
          font-family="Consolas"
          fill="{t['text']}">
SIEM .......... Splunk, Wazuh, ELK
    </text>

    <text x="620" y="245" font-size="18"
          font-family="Consolas"
          fill="{t['text']}">
Cloud ......... AWS
    </text>

    <text x="620" y="280" font-size="18"
          font-family="Consolas"
          fill="{t['text']}">
Projects ...... 4+
    </text>

    <text x="620" y="315" font-size="18"
          font-family="Consolas"
          fill="{t['text']}">
Monitoring .... Active
    </text>

    <text x="620" y="350" font-size="18"
          font-family="Consolas"
          fill="{t['accent']}">
[ONLINE] Splunk SIEM Lab
    </text>

    <text x="620" y="380" font-size="18"
          font-family="Consolas"
          fill="{t['accent']}">
[ONLINE] Aegis SOC Platform
    </text>

    <text x="620" y="410" font-size="18"
          font-family="Consolas"
          fill="{t['accent']}">
[ONLINE] Web Vulnerability Scanner
    </text>

    <!-- Terminal Prompt -->
    <text x="620"
          y="455"
          font-family="Consolas"
          font-size="18"
          fill="{t['accent']}">
chaitanya@github:~$
    </text>

    <rect x="815"
          y="438"
          width="12"
          height="18"
          fill="{t['accent']}">

        <animate attributeName="opacity"
                 values="1;0;1"
                 dur="1s"
                 repeatCount="indefinite"/>

    </rect>

</svg>
"""

    Path(f"{mode}_mode.svg").write_text(svg, encoding="utf-8")

print("Created dark_mode.svg")
print("Created light_mode.svg")