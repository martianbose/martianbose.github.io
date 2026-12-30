from dataclasses import dataclass
from html import escape
from pathlib import Path


@dataclass(frozen=True)
class ProjectCard:
    name: str
    summary: str
    repo_url: str


def build_html(title: str, projects: list[ProjectCard]) -> str:
    cards = "\n".join(
        f'    <article><h2><a href="{escape(p.repo_url)}">{escape(p.name)}</a></h2>'
        f"<p>{escape(p.summary)}</p></article>"
        for p in projects
    )
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        f"  <title>{escape(title)}</title>\n"
        "</head>\n"
        "<body>\n"
        f"  <main><h1>{escape(title)}</h1>\n{cards}\n  </main>\n"
        "</body>\n"
        "</html>\n"
    )


def write_site(output_dir: Path, title: str, projects: list[ProjectCard]) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "index.html"
    target.write_text(build_html(title, projects), encoding="utf-8")
    return target
