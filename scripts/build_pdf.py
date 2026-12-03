"""Generate the editorial English PDF handbook (`docs/Agent-Ops-Kit-Guide.pdf`) via headless Chrome."""
from __future__ import annotations

import html
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "docs" / "GUIDE.md"
DOCS_DIR = ROOT / "docs"
HTML_PATH = DOCS_DIR / "_guide_build.html"
PDF_PATH = DOCS_DIR / "Agent-Ops-Kit-Guide.pdf"
PREVIEW_DIR = DOCS_DIR / "_preview"

CHROME_CANDIDATES = (
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
)

SVG_ARCHITECTURE = """
<div class="diagram-box">
  <svg viewBox="0 0 760 355" xmlns="http://www.w3.org/2000/svg" class="arch-svg" role="img" aria-label="5-Layer Architecture">
    <defs>
      <style>
        .lbl { font-family: 'Segoe UI', system-ui, sans-serif; font-weight: 700; font-size: 12.5px; fill: #0f172a; }
        .sub { font-family: 'Segoe UI', system-ui, sans-serif; font-weight: 400; font-size: 11px; fill: #334155; }
        .tag { font-family: 'Consolas', monospace; font-weight: 700; font-size: 10.5px; }
      </style>
    </defs>
    <rect x="12" y="10" width="736" height="58" rx="8" fill="#eef2ff" stroke="#6366f1" stroke-width="1.5"/>
    <rect x="22" y="20" width="84" height="22" rx="4" fill="#4f46e5"/>
    <text x="64" y="35" text-anchor="middle" class="tag" fill="#ffffff">LAYER 5</text>
    <text x="120" y="33" class="lbl">Living State &amp; Memory (script-generated, zero AI)</text>
    <text x="120" y="52" class="sub">STATUS.md · Daily Digest · Human-approved improvement queue</text>

    <rect x="12" y="79" width="736" height="58" rx="8" fill="#fef2f2" stroke="#ef4444" stroke-width="1.5"/>
    <rect x="22" y="89" width="84" height="22" rx="4" fill="#dc2626"/>
    <text x="64" y="104" text-anchor="middle" class="tag" fill="#ffffff">LAYER 4</text>
    <text x="120" y="102" class="lbl">Deterministic Guardrails (PreToolUse / Pre-Commit Hooks)</text>
    <text x="120" y="121" class="sub">Block writes to read-only mounts, secrets, --no-verify, and existing lint configs</text>

    <rect x="12" y="148" width="736" height="58" rx="8" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
    <rect x="22" y="158" width="84" height="22" rx="4" fill="#059669"/>
    <text x="64" y="173" text-anchor="middle" class="tag" fill="#ffffff">LAYER 3</text>
    <text x="120" y="171" class="lbl">Modular Capabilities (Agent Skills — SKILL.md spec)</text>
    <text x="120" y="190" class="sub">Progressive disclosure: metadata (~100 tok) -&gt; body -&gt; scripts/ &amp; references/ on demand</text>

    <rect x="12" y="217" width="736" height="58" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
    <rect x="22" y="227" width="84" height="22" rx="4" fill="#2563eb"/>
    <text x="64" y="242" text-anchor="middle" class="tag" fill="#ffffff">LAYER 2</text>
    <text x="120" y="240" class="lbl">Workspace Map &amp; Conventions (&lt; 100 lines) + Local Cards</text>
    <text x="120" y="259" class="sub">AGENTS.md (open standard) + thin CLAUDE.md / GEMINI.md · CONTEXT.md (~20 lines)</text>

    <rect x="12" y="286" width="736" height="58" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <rect x="22" y="296" width="84" height="22" rx="4" fill="#334155"/>
    <text x="64" y="311" text-anchor="middle" class="tag" fill="#ffffff">LAYER 1</text>
    <text x="120" y="309" class="lbl">Identity &amp; Direction (&lt; 80 lines)</text>
    <text x="120" y="328" class="sub">PROFILE.md (stack, constraints) · OBJECTIVES.md (macro-goals with &quot;Done when&quot;)</text>
  </svg>
</div>
"""

SVG_ORCHESTRATION = """
<div class="diagram-box">
  <svg viewBox="0 0 760 195" xmlns="http://www.w3.org/2000/svg" class="arch-svg" role="img" aria-label="Brain and Arm Flow">
    <defs>
      <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
      </marker>
      <style>
        .t1 { font-family: 'Segoe UI', system-ui, sans-serif; font-weight: 700; font-size: 13px; fill: #0f172a; }
        .t2 { font-family: 'Segoe UI', system-ui, sans-serif; font-size: 11px; fill: #334155; }
        .mono { font-family: 'Consolas', monospace; font-weight: 700; font-size: 11px; fill: #1e293b; }
      </style>
    </defs>
    <rect x="14" y="16" width="270" height="122" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.6"/>
    <text x="30" y="40" class="t1">BRAIN · Research &amp; Plan</text>
    <text x="30" y="62" class="t2">• Long docs (&gt; 100 pp.) / dedicated reader</text>
    <text x="30" y="80" class="t2">• Architecture, forks &amp; second opinion</text>
    <text x="30" y="98" class="t2">• Isolated exploratory spikes in sandbox/</text>
    <text x="30" y="116" class="t2">• Fast/light models for daily steering</text>

    <line x1="286" y1="62" x2="470" y2="62" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>
    <rect x="320" y="34" width="118" height="22" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
    <text x="379" y="49" text-anchor="middle" class="mono">HANDOFF.md</text>
    <text x="379" y="80" text-anchor="middle" class="t2">Exact paths + RED/GREEN tests</text>

    <rect x="476" y="16" width="270" height="122" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="1.6"/>
    <text x="492" y="40" class="t1">ARM · Code &amp; Verify</text>
    <text x="492" y="62" class="t2">• Surgical edits in target repositories</text>
    <text x="492" y="80" class="t2">• Compact brief (&gt; 80% prompt cache)</text>
    <text x="492" y="98" class="t2">• Test suite + 6-phase Verification Loop</text>
    <text x="492" y="116" class="t2">• Atomic commits &amp; clean base branch</text>

    <path d="M 611 140 L 611 172 L 149 172 L 149 144" fill="none" stroke="#475569" stroke-width="1.8" marker-end="url(#arrow)"/>
    <rect x="268" y="159" width="224" height="22" rx="4" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
    <text x="380" y="174" text-anchor="middle" class="t2">Test evidence + Target Acceptance</text>
  </svg>
</div>
"""


def find_browser() -> Path:
    for cand in CHROME_CANDIDATES:
        if cand.exists():
            return cand
    for name in ("google-chrome", "chromium", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return Path(found)
    raise FileNotFoundError("Chrome/Edge binary not found for PDF rendering.")


def inline_md(text: str) -> str:
    tokens: list[str] = []

    def stash(m: re.Match[str]) -> str:
        tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(tokens) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    for i, tok in enumerate(tokens):
        text = text.replace(f"\x00CODE{i}\x00", tok)
    return text


def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    if lines and lines[0].startswith("# "):
        i = 1
        while i < len(lines) and (not lines[i].strip() or lines[i].startswith(">")):
            i += 1

    in_code = False
    code_lang = ""
    code_buf: list[str] = []
    list_stack: list[tuple[str, list[str]]] = []

    def flush_list() -> None:
        while list_stack:
            tag, items = list_stack.pop()
            out.append(f"<{tag}>" + "".join(f"<li>{it}</li>" for it in items) + f"</{tag}>")

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            flush_list()
            if not in_code:
                in_code = True
                code_lang = line[3:].strip()
                code_buf = []
            else:
                in_code = False
                raw = "\n".join(code_buf)
                if "LAYER 5" in raw and "LAYER 1" in raw:
                    out.append(SVG_ARCHITECTURE)
                elif "BRAIN · Research & Plan" in raw:
                    out.append(SVG_ORCHESTRATION)
                else:
                    cls = f' class="lang-{html.escape(code_lang)}"' if code_lang else ""
                    out.append(f"<pre><code{cls}>{html.escape(raw)}</code></pre>")
            i += 1
            continue
        if in_code:
            code_buf.append(line)
            i += 1
            continue
        stripped = line.strip()
        if not stripped:
            flush_list()
            i += 1
            continue
        if stripped == "---":
            flush_list()
            out.append('<hr class="section-sep"/>')
            i += 1
            continue
        m_h = re.match(r"^(#{1,4})\s+(.+)$", line)
        if m_h:
            flush_list()
            lvl = len(m_h.group(1))
            out.append(f"<h{lvl}>{inline_md(m_h.group(2).strip())}</h{lvl}>")
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s\-:|]+\|\s*$", lines[i + 1]):
            flush_list()
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline_md(h)}</th>" for h in headers)
            tr = "\n".join("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>")
            continue
        if stripped.startswith(">"):
            flush_list()
            bq: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{inline_md(' '.join(bq))}</p></blockquote>")
            continue
        m_ul = re.match(r"^\s*[-*]\s+(.+)$", line)
        m_ol = re.match(r"^\s*\d+\.\s+(.+)$", line)
        if m_ul or m_ol:
            tag = "ul" if m_ul else "ol"
            content = (m_ul or m_ol).group(1)  # type: ignore[union-attr]
            while i + 1 < len(lines) and re.match(r"^\s{2,}\S", lines[i + 1]) and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i + 1]):
                i += 1
                content += " " + lines[i].strip()
            if not list_stack or list_stack[-1][0] != tag:
                flush_list()
                list_stack.append((tag, []))
            list_stack[-1][1].append(inline_md(content))
            i += 1
            continue
        flush_list()
        para = [stripped]
        while (
            i + 1 < len(lines)
            and lines[i + 1].strip()
            and not lines[i + 1].startswith("#")
            and not lines[i + 1].startswith("```")
            and not lines[i + 1].strip().startswith("|")
            and not lines[i + 1].strip().startswith(">")
            and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i + 1])
            and lines[i + 1].strip() != "---"
        ):
            i += 1
            para.append(lines[i].strip())
        out.append(f"<p>{inline_md(' '.join(para))}</p>")
        i += 1

    flush_list()
    return "\n".join(out)


CSS = """
@page {
  size: A4;
  margin: 18mm 17mm 20mm 17mm;
  @bottom-left {
    content: "Agent Ops Kit · The Personal AI Ecosystem";
    font-family: 'Segoe UI', system-ui, sans-serif;
    font-size: 8.5pt;
    color: #64748b;
  }
  @bottom-right {
    content: "Page " counter(page) " / " counter(pages);
    font-family: 'Segoe UI', system-ui, sans-serif;
    font-size: 8.5pt;
    color: #64748b;
  }
}
@page :first {
  margin: 0;
  @bottom-left { content: none; }
  @bottom-right { content: none; }
}
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif; font-size: 10pt; line-height: 1.54; color: #1e293b; margin: 0; }
.cover {
  height: 297mm;
  padding: 28mm 22mm 24mm 22mm;
  background: linear-gradient(155deg, #0f172a 0%, #1e293b 58%, #1e3a5f 100%);
  color: #f8fafc;
  display: flex; flex-direction: column; justify-content: space-between;
  page-break-after: always;
}
.cover-badge { display: inline-block; padding: 5px 12px; border-radius: 999px; background: rgba(59,130,246,.22); border: 1px solid rgba(147,197,253,.45); color: #bfdbfe; font-size: 9pt; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; }
.cover h1 { font-size: 32pt; line-height: 1.15; margin: 18px 0 14px 0; color: #fff; letter-spacing: -.02em; }
.cover .subtitle { font-size: 13pt; line-height: 1.5; color: #cbd5e1; max-width: 155mm; margin: 0; }
.cover-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 26px; }
.cover-card { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.14); border-radius: 10px; padding: 13px 15px; }
.cover-card .k { font-size: 8.5pt; text-transform: uppercase; letter-spacing: .06em; color: #93c5fd; font-weight: 700; margin-bottom: 4px; }
.cover-card .v { font-size: 9.8pt; color: #e2e8f0; line-height: 1.4; }
.cover-footer { border-top: 1px solid rgba(255,255,255,.18); padding-top: 14px; display: flex; justify-content: space-between; font-size: 9pt; color: #94a3b8; }
h2 { font-size: 15.5pt; color: #0f172a; margin: 22px 0 9px 0; padding-bottom: 5px; border-bottom: 2px solid #2563eb; break-after: avoid; }
h3 { font-size: 11.8pt; color: #1e3a8a; margin: 15px 0 6px 0; break-after: avoid; }
h4 { font-size: 10.3pt; color: #0f172a; margin: 12px 0 5px 0; break-after: avoid; }
p { margin: 0 0 9px 0; }
ul, ol { margin: 4px 0 10px 0; padding-left: 20px; }
li { margin-bottom: 4px; }
code { font-family: 'Cascadia Code', 'Consolas', monospace; font-size: 8.9pt; background: #f1f5f9; color: #0f172a; padding: 1px 5px; border-radius: 4px; }
pre { background: #f8fafc; border: 1px solid #cbd5e1; border-left: 3.5px solid #2563eb; border-radius: 6px; padding: 10px 12px; margin: 8px 0 12px 0; white-space: pre-wrap; word-break: break-word; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 8.5pt; line-height: 1.45; }
table { width: 100%; border-collapse: collapse; margin: 10px 0 14px 0; font-size: 9pt; }
thead th { background: #0f172a; color: #fff; text-align: left; padding: 7px 9px; font-weight: 600; }
tbody td { padding: 6.5px 9px; border-bottom: 1px solid #e2e8f0; vertical-align: top; }
tbody tr:nth-child(even) { background: #f8fafc; }
tr { break-inside: avoid; }
blockquote { margin: 10px 0; padding: 9px 13px; background: #eff6ff; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; break-inside: avoid; }
blockquote p { margin: 0; }
.diagram-box { margin: 12px 0 14px 0; break-inside: avoid; }
.arch-svg { width: 100%; height: auto; display: block; }
hr.section-sep { border: none; border-top: 1px solid #e2e8f0; margin: 16px 0; }
"""


IT_COVER = """
  <section class="cover">
    <div>
      <span class="cover-badge">Guida per neofiti · Kit open source</span>
      <h1>Primi passi<br/>con le IA</h1>
      <p class="subtitle">
        Un primo prompt da incollare, le IA principali a confronto e come integrarle nel lavoro di ogni giorno
        con VS Code e Antigravity.
      </p>
    </div>
    <div class="cover-footer">
      <span>github.com/fmanconi/agent-ops-kit · Licenza MIT</span>
      <span>Dicembre 2026</span>
    </div>
  </section>
"""


def build(preview: bool = False, italian: bool = False) -> None:
    global PDF_PATH
    md_path = MD_PATH
    if italian:
        md_path = DOCS_DIR / "it" / "primi-passi.md"
        PDF_PATH = DOCS_DIR / "it" / "Primi-Passi-con-le-IA.pdf"
    md_text = md_path.read_text(encoding="utf-8")
    body_html = md_to_html(md_text)
    doc = f"""<!DOCTYPE html>
<html lang="{'it' if italian else 'en'}">
<head><meta charset="utf-8"/><title>Agent Ops Kit — Field Guide</title><style>{CSS}</style></head>
<body>
  {IT_COVER if italian else ""}
  {"" if italian else '''<section class="cover">
    <div>
      <span class="cover-badge">Field Manual · Open Source Kit</span>
      <h1>The Personal AI<br/>Ecosystem</h1>
      <p class="subtitle">
        A practical guide to integrating coding AIs into daily engineering work: 5-layer architecture,
        workspace conventions, multi-agent orchestration, prompt-cache hygiene, and portable patterns.
      </p>
      <div class="cover-grid">
        <div class="cover-card">
          <div class="k">Problem Solved</div>
          <div class="v">Eliminate rule drift across AI tools, blind repo exploration, and broken prose constraints.</div>
        </div>
        <div class="cover-card">
          <div class="k">Core Method</div>
          <div class="v">Single Source of Truth, 3-stage progressive disclosure, and deterministic stdlib guardrails.</div>
        </div>
        <div class="cover-card">
          <div class="k">Included Artifacts</div>
          <div class="v">AGENTS.md templates, 7 Agent Skills (SKILL.md), 3 Python hooks, and a safe bootstrap CLI.</div>
        </div>
        <div class="cover-card">
          <div class="k">Compatibility</div>
          <div class="v">Tool-agnostic: works with Claude Code, OpenAI Codex, Antigravity/Gemini, Cursor, and Copilot.</div>
        </div>
      </div>
    </div>
    <div class="cover-footer">
      <span>github.com/fmanconi/agent-ops-kit · MIT License</span>
      <span>December 2026</span>
    </div>
  </section>'''}
  <main class="content">{body_html}</main>
</body>
</html>
"""
    HTML_PATH.write_text(doc, encoding="utf-8")
    browser = find_browser()
    subprocess.run(
        [str(browser), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={PDF_PATH}", HTML_PATH.as_uri()],
        check=True,
    )
    HTML_PATH.unlink(missing_ok=True)
    print(f"Generated {PDF_PATH} ({PDF_PATH.stat().st_size} bytes)")

    if preview:
        import pymupdf  # type: ignore

        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        pdf = pymupdf.open(str(PDF_PATH))
        print(f"Pages: {len(pdf)}")
        for idx, page in enumerate(pdf, start=1):
            page.get_pixmap(dpi=120).save(str(PREVIEW_DIR / f"en_{idx:02d}.png"))


if __name__ == "__main__":
    import sys

    build(preview=False, italian="--it" in sys.argv)
