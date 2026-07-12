from pathlib import Path

svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="350">
    <rect width="100%" height="100%" fill="#0d1117"/>

    <text x="40" y="60"
          font-family="Consolas"
          font-size="22"
          fill="#3fb950">
chaitanya@soc
    </text>

    <text x="40" y="95"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
---------------------------------------
    </text>

    <text x="40" y="135"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
Role .......... SOC Analyst
    </text>

    <text x="40" y="165"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
University .... VIT Bhopal
    </text>

    <text x="40" y="195"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
Focus ......... Detection Engineering
    </text>

    <text x="40" y="225"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
SIEM .......... Splunk, Wazuh, ELK
    </text>

    <text x="40" y="255"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
Cloud ......... AWS
    </text>

    <text x="40" y="285"
          font-family="Consolas"
          font-size="18"
          fill="#c9d1d9">
Monitoring .... Active
    </text>

    <text x="40" y="325"
          font-family="Consolas"
          font-size="18"
          fill="#3fb950">
chaitanya@github:~$ █
    </text>
</svg>
"""

Path("dark_mode.svg").write_text(svg, encoding="utf-8")

print("Created dark_mode.svg")