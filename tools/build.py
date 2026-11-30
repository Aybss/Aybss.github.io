import html
E=html.escape
REL="https://github.com/Aybss/Aybss.github.io/releases/download/v1.0/"

featured=[
dict(slug="spellwright",steps=True,stats=[("5","floors in one dungeon"),("4","special room types placed by rules"),("1 seed","rebuilds the exact same level")],team="Team of 8",status="Playable build",title="Spellwright",
 tagline="Every run is a new dungeon",
 desc="A first-person spell-building roguelike prototype made in Unity 6. Every run takes place in a newly generated, multi-floor dungeon.",
 role="Level generation programmer. I owned the generator that builds every dungeon, keeps it playable, and dresses it so it looks hand-made.",
 bullets=["Grid-based room placement with rotated prefabs, door-socket hallways and rule-placed special rooms",
          "Multi-floor dungeons joined by planned ramps",
          "Validation pass so every room and the boss are reachable, with connector rooms and seed retries"],
 more=["Seed and settings. Each run starts from a seed, so the same seed always rebuilds the same dungeon. Designers set the room count, hallway length, chances for large rooms, corridors and extra loops, and enemy counts per floor",
       "Room placement. Rooms are hand-built prefabs placed and rotated on a grid, each with marked door sockets where connections can attach",
       "Hallways. Corridors are routed between door sockets to join the rooms, with optional extra loops so the layout is not a single straight line",
       "Floors and ramps. Larger dungeons stack up to five floors, with ramp cells reserved first and hallways routed around them so the floors connect",
       "Special rooms. The start room, shop, treasure room and boss room are placed by rules, such as keeping the boss a minimum distance from the start",
       "Validation. The generator checks that every room and the boss can be reached. It adds connector rooms where needed, and if a layout still fails it retries with a new seed",
       "Theming and dressing. Each quarter of a floor gets its own theme, and walls are dressed with props, lights and decals while doorways stay clear",
       "Gameplay setup. Enemies are spawned per room, combat rooms lock their gates until cleared, and portals link the special rooms back to the start hub"],
 tags=["Unity 6","C#","Procedural generation","NavMesh","ScriptableObjects"],
 video=("spellwright-reel.mp4","spellwright-reel-poster.jpg","Spellwright generator clips showing generated dungeons, one to five floors, quadrant themes, special rooms, the start room hub, the door frame fix and a seed retry"),
 links=[("Download installer",REL+"GAM300_M3_Team02_Spellwright_Installer.exe",True)],
 sha="1e74715bce743fc0d2bc93d05ec8d8f006f29440120f8f86c6d2aa00ba8bcb01"),
dict(slug="blast-arena",stats=[("0.3%","idle server CPU, from 198%"),("0","freezes at 45 ms jitter, from 96"),("116","automated checks")],deep="/projects/blast-arena/",team="Team of 2",status="Source on GitHub",title="Blast Arena",
 tagline="Secure real-time multiplayer over DDS (Data Distribution Service)",
 desc="A real-time, distributed and secure Bomberman-style multiplayer simulation in C for the Low-Level Programming course. Builds on Linux (Ubuntu on Windows Subsystem for Linux) and macOS.",
 role=None,
 bullets=["Authoritative server at 60 Hz with 30 Hz snapshots over DDS publish and subscribe topics, with tuned Quality of Service (QoS) reliability settings",
          "Jitter-buffered interpolation with 0 freezes, versus 54 to 96 with arrival-time interpolation under 30 to 45 ms of jitter",
          "DDS Security with certificate authentication, encrypted traffic and per-topic access control"],
 more=["The server rejects inputs that try to control another player, and a one-time join code issues player certificates",
       "Unit tests for the game rules and interpolation (116 checks)",
       "Memory and correctness checks with AddressSanitizer, UndefinedBehaviorSanitizer (UBSan) and Valgrind, plus perf profiling, all documented"],
 tags=["C","Cyclone DDS","DDS Security","OpenGL","Linux and WSL","CMake"],
 video=("blast-arena-reel.mp4","blast-arena-poster.jpg","Blast Arena recorded gameplay with four players, a round countdown, bombs and round wins"),
 links=[("Source","https://github.com/Aybss/csd3116-teamproject-bomberman",True)]),
dict(slug="pistol-mayhem",team="Team of 4",status="Playable build",title="Pistol Mayhem",
 tagline="Weapons that react with the world",
 desc="A Noita-inspired, physics-driven game built on our own custom engine, where weapons interact with the elements in the world, such as water combined with electricity.",
 role="Enemy AI, shaders and rendering. I built the enemy AI and wrote the shaders and rendering for the game.",
 bullets=["Enemy AI built with object-oriented programming (OOP) as a class hierarchy, with enemy types inheriting shared behaviour from a base class",
          "Line-of-sight checks so enemies only react to the player when they can see them",
          "Shaders and rendering for the game's visuals"],
 tags=["Custom engine","C++","Game AI","OOP","Shaders","Rendering"],
 video=("pistol-mayhem-reel.mp4","pistol-mayhem-poster.jpg","Pistol Mayhem trailer showing enemies being shot, a portal, water and fire spreading through wooden platforms"),
 links=[("Download zip, 2 MB","downloads/Pistol%20Mayhem.zip",True)],
 sha="041717cef14c440ddce7b0323c918f53f8ee1611c78f5dae5251e578276b1c2b"),
dict(slug="fools-gambit",team="Team project",status="Playable build",title="Fool's Gambit",
 tagline="A tarot-styled 2D fighter",
 desc="A 2D fighting game with a hand-drawn, tarot-card style.",
 role="Rendering programmer. I built the game's rendering in OpenGL and C++, and wrote the shaders and visual effects.",
 bullets=["Rendering in C++ and OpenGL","Shaders written in GLSL (OpenGL Shading Language)","Visual effects (VFX) built on the shader pipeline"],
 tags=["C++","OpenGL","GLSL","Shaders","VFX"],
 video=("fools-gambit-reel.mp4","fools-gambit-poster.jpg","Fool's Gambit gameplay from two matches, with attacks, hit effects, falling pillars and the round timer"),
 links=[("Download installer",REL+"Fools_Gambit_Setup.exe",True)],
 sha="f66a049a138d0dd136d99c50c00123e2ee442c409d4ea02ef4795450daf24057"),
dict(slug="tanknet",stats=[("6","players per match"),("60 Hz","server simulation"),("20 Hz","state updates to clients")],team="Team of 3",status="Source on GitHub",title="TankNet",
 tagline="LAN tank battles with voice chat",
 desc="A networked real-time multiplayer tank arena in C++17 and SFML (Simple and Fast Multimedia Library), played over a local area network (LAN) with built-in voice chat.",
 role=None,
 bullets=["Server-authoritative design over non-blocking UDP (User Datagram Protocol), for up to 6 players",
          "Custom binary protocol, LAN discovery and 20 Hz state replication on a 60 Hz fixed-timestep server",
          "Voice chat with the Opus codec and a jitter buffer"],
 tags=["C++17","SFML","UDP","Opus","Networking"],
 video=("tanknet-reel.mp4","tanknet-poster.jpg","TankNet footage showing the lobby with bots, a match with pickups and a round-over slow-motion replay, and the tank skin shop"),
 links=[("Source","https://github.com/Aybss/csd2160-lan-game",True)]),
dict(slug="castle",stats=[("3","agent types with different impairments"),("6","ranked survival goals"),("C++","backend for GOAP and A*")],team="Team of 5",status="Demo",title="Project C.A.S.T.L.E.",
 tagline="Constrained Agents' Survival, Traversal, and Localized Engineering",
 desc="How do agents with different abilities work together toward one goal? Three agents, each seeing the world through its own impairment, survive in a generated forest maze and build a house together.",
 role=None,
 bullets=["Goal-Oriented Action Planning (GOAP), where each agent chains small actions into a plan to reach a goal. The planner runs A* search over possible world states, with goals ranked thirst, hunger, fatigue, deliver, gather, explore",
          "SLAM (Simultaneous Localization and Mapping) style sharing, where agents build their own maps as they explore and merge them with a bitwise merge when they meet",
          "GOAP and A* pathfinding run in an unmanaged C++ backend that Unity calls into, keeping CPU cost low"],
 more=["The visually impaired agent finds food by sound and only senses adjacent tiles",
       "The hearing impaired agent maps the maze quickly by sight but cannot hear",
       "The mobility impaired agent is the only one that can build, and tires twice as fast per tile",
       "Each agent decides using only its own memory and fog of war, separate from the true world map",
       "Terrain from Prim's minimum spanning trees (MST) for rivers and paths, with a breadth-first search (BFS) flood fill that finds cut-off land and Bresenham line bridges to reconnect it"],
 tags=["C++","Unity","AI","Pathfinding","GOAP"],
 video=("castle-reel.mp4","castle-poster.jpg","C.A.S.T.L.E. footage showing the generated maze map, agents moving through the 3D world, and the shared fog-of-war map being revealed"),
 links=[("Demo files","https://mega.nz/folder/Y2gxRY5D#5KpCLYMxwmNbxpIgVVjrAw",True)]),
]
more=[
dict(slug="udp-transfer",stats=[("25 B","packet header"),("64","packets in flight"),("16","clients at once")],title="Reliable File Transfer over UDP",tagline="Reliable delivery on an unreliable protocol",
 desc="Clients browse files over TCP (Transmission Control Protocol), then download them over UDP (User Datagram Protocol) made reliable with Go-Back-N, a sliding window that resends from the first lost packet. It uses cumulative acknowledgements (ACKs), a packed 25-byte header, and one socket serving many sessions.",
 tags=["C++","Winsock2","TCP","UDP"],
 imgs=[("udp-gbn.svg","Go-Back-N sequence diagram with a lost packet, duplicate ACKs, a timeout and retransmission"),("udp-header.svg","Packet header layout and session flow")],
 links=[("Source","https://github.com/Aybss/udp-transfer")]),
dict(slug="deepfake-detector",stats=[("3","sites scanned"),("3","overlay result states")],title="Deepfake Detector",tagline="Flags deepfakes while you browse",
 desc="A Chrome extension that scans YouTube, Facebook and Twitter videos and shows a verdict overlay. Team of 4 at Temasek Polytechnic. I did the design, the user interface (UI) and user experience (UX) prototype, and the Deepware API (Application Programming Interface) integration.",
 tags=["JavaScript","Chrome Extensions","REST APIs"],
 imgs=[("deepfake-ui.jpg","Deepfake Detector popup and overlay states"),("deepfake-flow.svg","Deepfake Detector flow diagram")],
 links=[]),
dict(slug="mp-ache",stats=[("3","key sizes, 32 to 128 bit"),("2","parallel models, MPI and OpenMP")],title="MP-ACHE",tagline="Compute on data you cannot read",
 desc="MP-ACHE stands for Major Project, Arithmetic Circuit Homomorphic Encryption. A research extension that speeds up encrypted computing with parallel processing. 32, 64 and 128-bit encrypted computations parallelised with MPI (Message Passing Interface), with the OpenMP (Open Multi-Processing) and MPI versions joined through Paramiko SSH (Secure Shell). Team of 2.",
 tags=["C","Python","MPI","OpenMP"],
 imgs=[("mpache-arch.svg","MP-ACHE architecture diagram")],
 links=[("Source","https://github.com/Aybss/MP-ACHE")]),
]

def media(p):
    if p.get("video"):
        v,poster,alt=p["video"]
        inner=f'<video src="assets/{v}" poster="assets/{poster}" autoplay muted loop playsinline preload="metadata" aria-label="{E(alt)}"></video>'
        cls="shot video"
    else:
        inner="".join(f'<img src="assets/{f}" alt="{E(a)}" loading="lazy"{" class=\"on\"" if i==0 else ""}>' for i,(f,a) in enumerate(p["imgs"]))
        cls="shot slideshow"
        if len(p["imgs"])>1: inner+='<span class="dots">'+'<i></i>'*len(p["imgs"])+'</span>'
    return f'''<div class="term"><div class="bar"><span class="ttl">{p["slug"]}</span><span class="win"><i></i><i></i><i></i></span></div><div class="{cls}">{inner}</div></div>'''

def stath(p):
    if not p.get("stats"): return ""
    return '<div class="stats">'+"".join(f'<div><b>{E(n)}</b><span>{E(l)}</span></div>' for n,l in p["stats"])+'</div>'

def links(p):
    out=""
    if p.get("deep"): out+=f'<a class="lnk" href="{p["deep"]}">Read the deep dive<span class="arr" aria-hidden="true"></span></a>'
    for l in p.get("links",[]):
        out+=f'<a class="lnk" href="{l[1]}">{E(l[0])}<span class="arr" aria-hidden="true"></span></a>'
    if p.get("sha"):
        out+=f'<details class="sha"><summary>SHA-256</summary><code>{p["sha"]}</code></details>'
    return out

rows=""
for n,p in enumerate(featured,1):
    lis="".join(f"<li>{E(b)}</li>" for b in p["bullets"])
    moreh=""
    if p.get("more"):
        def fmt(b):
            h,sep,rest=b.partition(". ")
            return f"<b>{E(h)}.</b> {E(rest)}" if sep and len(h.split())<=4 and p.get("steps") else E(b)
        label="How the level generation works" if p.get("steps") else "More details"
        moreh=f'<details class="more"><summary>{label}</summary><ul>'+"".join(f"<li>{fmt(b)}</li>" for b in p["more"])+"</ul></details>"
    roleh=f'<p class="role"><b>My role</b> {E(p["role"])}</p>' if p.get("role") else ""
    rows+=f'''
  <article class="feat reveal{" flip" if n%2==0 else ""}" id="{p["slug"]}">
    {media(p)}
    <div class="info">
      <div class="meta"><span class="num">{n:02d}</span><span class="rule"></span><span>{E(p["team"])}</span><span class="dot"></span><span class="stat">{E(p["status"])}</span></div>
      <h3>{E(p["title"])}</h3>
      <p class="tagline">{E(p["tagline"])}</p>
      {stath(p)}
      <p class="desc">{E(p["desc"])}</p>
      {roleh}
      <ul class="pts">{lis}</ul>
      {moreh}
      <ul class="tags">{"".join(f"<li>{E(t)}</li>" for t in p["tags"])}</ul>
      <div class="links">{links(p)}</div>
    </div>
  </article>
'''
cards=""
for p in more:
    cards+=f'''
    <article class="mini reveal" id="{p["slug"]}">
      {media(p)}
      <h3>{E(p["title"])}</h3>
      <p class="tagline">{E(p["tagline"])}</p>
      {stath(p)}
      <p class="desc">{E(p["desc"])}</p>
      <ul class="tags">{"".join(f"<li>{E(t)}</li>" for t in p["tags"])}</ul>
      <div class="links">{links(p)}</div>
    </article>'''

history=[
("2024 to now","BSc Computer Science in Real-Time Interactive Simulation","DigiPen Institute of Technology Singapore, Singapore Institute of Technology",None),
("Apr 2022 to Jun 2022","Temporary Staff","BGC Group, placed at Republic Polytechnic","Processed around 7,000 bursary applications and income documents, calculated per capita and gross monthly household income, and answered student emails."),
("Sep 2021 to Feb 2022","IT Audit Intern","UOB Kay Hian","Wrote up issues with risk ratings and recommendations, and followed up on remediation."),
("2019 to 2022","Diploma in Cybersecurity and Digital Forensics","Temasek Polytechnic",None),
("2017","Volunteer","Willing Hearts","Prepared meals in the soup kitchen and supported food distribution logistics at one of its branches."),
("Jun 2016","Volunteer","St Luke's ElderCare, SLECAGE Programme","Spent time talking with elderly clients and helped prepare activities for them."),
]
hist="".join(f'''
    <li class="reveal"><span class="when">{E(w)}</span><div><h3>{E(t)}</h3><p class="org">{E(o)}</p>{f"<p>{E(d)}</p>" if d else ""}</div></li>''' for w,t,o,d in history)

skills=[("Languages",["C++ (C++17)","C","Python","C#, HLSL, GLSL, Lua"]),
("Networking",["UDP and TCP","Cyclone DDS, publish and subscribe, QoS","Custom binary protocols","State replication, jitter buffers, voice over IP (VoIP) with Opus"]),
("Systems",["Multithreading","Profiling with perf and optimisation","AddressSanitizer, UBSan, Valgrind","CMake, Git, Linux and Windows Subsystem for Linux (WSL) builds"]),
("Simulation and graphics",["OpenGL and GLSL shaders","A*, GOAP, path planning","Procedural generation","Unity, ECS architecture"]),
("Security",["DDS Security, certificates, access control","Diploma in Cybersecurity and Digital Forensics","Vulnerability management reviews","Third-party risk reviews"]),
("Data and machine learning",["Python with Pandas","Machine learning, intro and intermediate","Deep learning and computer vision","Data visualisation and geospatial analysis",'<a class="inl" href="https://www.kaggle.com/ayobyantzen">Seven Kaggle Learn certificates</a>'])]
sk="".join(f'<div class="reveal"><h3>{E(h)}</h3><ul>{"".join(f"<li>{i if i.startswith(chr(60)) else E(i)}</li>" for i in items)}</ul></div>' for h,items in skills)

page=open("tools/template.html").read()
page=page.replace("{{ROWS}}",rows).replace("{{CARDS}}",cards).replace("{{HIST}}",hist).replace("{{SKILLS}}",sk)
import hashlib,re as _re,os as _os
def _bust(m):
    f=m.group(1); path=_os.path.join("assets",f)
    if not _os.path.exists(path): return m.group(0)
    h=hashlib.md5(open(path,"rb").read()).hexdigest()[:8]
    return f"assets/{f}?v={h}"
page=_re.sub(r'(?<!https://ayobyantzen.com/)assets/([A-Za-z0-9_.\-]+\.(?:mp4|jpg|png|svg))',_bust,page)
open("index.html","w").write(page)
# deep dive page for Blast Arena
import re as _r2
body=open("tools/blast_body.html").read()
head_end=page.index("</header>")+len("</header>")
pre=page[:head_end]
pre=pre.replace("<title>Ayob Yantzen | Computer Science Student, Networking and Real-Time Simulation</title>","<title>Blast Arena deep dive | Ayob Yantzen</title>")
pre=pre.replace('<link rel="canonical" href="https://ayobyantzen.com/">','<link rel="canonical" href="https://ayobyantzen.com/projects/blast-arena/">')
pre=pre.replace('<meta property="og:url" content="https://ayobyantzen.com/">','<meta property="og:url" content="https://ayobyantzen.com/projects/blast-arena/">')
pre=_r2.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="How Ayob Yantzen and Soh Wei Jie built Blast Arena, a secure real-time multiplayer simulation in C over DDS, with smooth interpolation, low CPU use and DDS Security.">',pre,count=1)
foot_start=page.index('<footer id="contact">')
post=page[foot_start:]
post=post.replace("</footer>\n</div>","</footer>",1)
deep=pre+"\n"+body+"\n"+post
deep=_r2.sub(r'(href|src|poster)="(assets/|favicon|apple-touch)',lambda m:f'{m.group(1)}="/{m.group(2)}',deep)
_os.makedirs("projects/blast-arena",exist_ok=True)
open("projects/blast-arena/index.html","w").write(deep)
print("ok",len(page))
