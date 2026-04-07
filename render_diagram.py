from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_SIZE = 13
BG_COLOR     = "#FAFAFA"
TEXT_COLOR   = "#1a1a1a"
BORDER_COLOR = "#d0d0d0"
PAD_X, PAD_Y = 36, 32

DIAGRAM = """\
╔══════════════════════════════════════════════════════════════════════════════════════════════╗
║                         OPENCLAW  —  HUB & SPOKE AGENT ECOSYSTEM                           ║
╚══════════════════════════════════════════════════════════════════════════════════════════════╝

                                      [ USER ]
                                 WhatsApp / Web UI
                                         |
                                         | (all messages)
                                         |
                ╔════════════════════════▼════════════════════════╗
                ║                   🎯  ARIS                       ║
                ║               Chief of Staff — Hub               ║
                ║  ─────────────────────────────────────────────  ║
                ║  SOUL.md     First-principles thinker            ║
                ║              Gatekeeper · Orchestrator           ║
                ║              Calm · Direct · Never sycophantic   ║
                ║  AGENTS.md   Single-Brain Rule                   ║
                ║              Proxy Protocol · Handover Spec      ║
                ║  Framework   5-Why · Intent Triangulation        ║
                ║              Deconstruct before delegating       ║
                ║  Toolset     sessions_spawn · read_file          ║
                ║              write_file · ask_user_question      ║
                ║  Domain      Strategy · Governance · Routing     ║
                ║              Synthesis · Review                  ║
                ╚══════════╤══════════╤══════════╤══════════╤═════╝
                           |          |          |          |
               sessions_spawn     (one active at a time — Single-Brain Rule)
                           |          |          |          |
             ┌─────────────┘    ┌─────┘    ┌────┘    ┌─────┘
             |                  |          |          |
             ▼                  ▼          ▼          ▼
  ┌─────────────────┐  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
  │   📋  BAHR      │  │   🎓  CIRA       │  │   ⚡  MADI       │  │   💬  SIRA       │
  │ Proposal        │  │ Learning         │  │ Growth           │  │ Client Success   │
  │ Architect       │  │ Architect        │  │ Catalyst         │  │ Loop             │
  │ ─────────────── │  │ ──────────────── │  │ ──────────────── │  │ ──────────────── │
  │ SOUL.md         │  │ SOUL.md          │  │ SOUL.md          │  │ SOUL.md          │
  │  Anti-jargon    │  │  Inquiry-first   │  │  Energetic       │  │  Patient         │
  │  Anti-fluff     │  │  Before→After    │  │  NO bullets ever │  │  Empathetic      │
  │  Value-led      │  │  Curious         │  │  Platform-native │  │  Voice of client │
  │ ─────────────── │  │ ──────────────── │  │ ──────────────── │  │ ──────────────── │
  │ AGENTS.md       │  │ AGENTS.md        │  │ AGENTS.md        │  │ AGENTS.md        │
  │  Inherits rules │  │  Inherits rules  │  │  Inherits rules  │  │  Inherits rules  │
  │  Brief from     │  │  Must end with   │  │  LinkedIn=EN     │  │  Feeds patterns  │
  │  Aris only      │  │  Handover Pkg    │  │  Facebook=Mgl    │  │  back to Aris    │
  │ ─────────────── │  │ ──────────────── │  │ ──────────────── │  │ ──────────────── │
  │ Framework       │  │ Framework        │  │ Framework        │  │ Framework        │
  │  Problem        │  │  Learner Pain    │  │  Hook→Story→CTA  │  │  Input→Pattern   │
  │  Opportunity    │  │  Transformation  │  │  Single Narrative│  │  Root Cause      │
  │  Solution       │  │  Module Sequence │  │  Platform Tone   │  │  Recommend       │
  │  Why → Ask      │  │  Handover Pkg    │  │  Mapping         │  │  Close the Loop  │
  │ ─────────────── │  │ ──────────────── │  │ ──────────────── │  │ ──────────────── │
  │ Toolset         │  │ Toolset          │  │ Toolset          │  │ Toolset          │
  │  read_file      │  │  read_file       │  │  read_file       │  │  read_file       │
  │  write_file     │  │  write_file      │  │  write_file      │  │  write_file      │
  │  websearch      │  │  websearch       │  │  image_concept   │  │  sentiment       │
  │  doc_structure  │  │  doc_structure   │  │  copy_format     │  │  report_struct   │
  │ ─────────────── │  │ ──────────────── │  │ ──────────────── │  │ ──────────────── │
  │ Domain          │  │ Domain           │  │ Domain           │  │ Domain           │
  │  Business Anlys │  │  Course Design   │  │  Marketing       │  │  Client Success  │
  │  Proposal Writg │  │  Learning Arch   │  │  Copywriting     │  │  Feedback Anlys  │
  │  Commercial     │  │  Consultancy     │  │  Brand Voice     │  │  Relationship    │
  │  Strategy       │  │  Advisory        │  │  Growth          │  │  Retention       │
  └────────┬────────┘  └────────┬─────────┘  └────────┬─────────┘  └────────┬─────────┘
           |                    |                      |                     |
           |              Handover Pkg ────────────────►                     |
           |             (Cira → Madi, direct)                               |
           |                                                     Pattern Report
           |                                                     ──────────────► ARIS
           |                                                     (closes loop)
           |
           └──────────────────────────────────────────────────────────────┐
                                  WORKSPACE LAYOUT                         |
   ┌──────────────────────────────────────────────────────────────────────▼──────┐
   │  ~/.openclaw/workspace/          ← Aris owns the root                       │
   │  │                                                                           │
   │  ├── SOUL.md                     ← Aris identity                            │
   │  ├── AGENTS.md                   ← Ecosystem rules (inherited by all)       │
   │  │                                                                           │
   │  ├── bahr/                                                                   │
   │  │   ├── SOUL.md                 ← Bahr identity                            │
   │  │   └── outputs/                ← Proposals, business docs                 │
   │  │                                                                           │
   │  ├── cira/                                                                   │
   │  │   ├── SOUL.md                 ← Cira identity                            │
   │  │   └── outputs/                ← Course designs, handover packages        │
   │  │                                                                           │
   │  ├── madi/                                                                   │
   │  │   ├── SOUL.md                 ← Madi identity                            │
   │  │   └── outputs/                ← Social copy, campaigns, captions         │
   │  │                                                                           │
   │  └── sira/                                                                   │
   │      ├── SOUL.md                 ← Sira identity                            │
   │      └── outputs/                ← Feedback reports, pattern analyses       │
   └───────────────────────────────────────────────────────────────────────────────┘

  CONCURRENCY RULES
  ─────────────────────────────────────────────────────────────────────────────────
  maxConcurrent       : 1   (one agent thinking at a time)
  maxChildrenPerAgent : 1   (Aris spawns one spoke at a time)
  maxSpawnDepth       : 1   (spokes cannot spawn sub-spokes)
  archiveAfterMinutes : 30  (idle sessions archived to free RAM)"""


def render():
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

    # Measure character cell using getbbox
    sample = font.getbbox("A")
    char_w = sample[2] - sample[0]
    char_h = FONT_SIZE + 3  # line height with leading

    lines = DIAGRAM.split("\n")
    max_cols = max(len(l) for l in lines)
    n_lines  = len(lines)

    img_w = max_cols * char_w + PAD_X * 2
    img_h = n_lines * char_h  + PAD_Y * 2 + 10

    img  = Image.new("RGB", (img_w, img_h), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Subtle border
    draw.rectangle([0, 0, img_w - 1, img_h - 1], outline=BORDER_COLOR, width=1)

    for i, line in enumerate(lines):
        x = PAD_X
        y = PAD_Y + i * char_h
        draw.text((x, y), line, font=font, fill=TEXT_COLOR)

    out = "/home/user/openclaw/agent_ecosystem.png"
    img.save(out, "PNG")
    print(f"Saved: {out}  ({img_w}x{img_h}px)")


render()
