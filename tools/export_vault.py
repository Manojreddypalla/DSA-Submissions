"""Turn the repository's problem folders into Obsidian reading notes."""

import hashlib
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote

from markdownify import markdownify


REPO = Path(__file__).resolve().parents[1]
VAULT = REPO / "DSA Notes"
HOME = Path("Start Here.md")
TOPICS = Path("LeetCode Topics.md")
PERSONAL = Path("Revision Notes.md")
PROGRESS = Path("Review Progress.md")
LANGUAGES = {".cpp": "cpp", ".py": "python", ".java": "java"}
DOCUMENTS = {".md", ".txt"}
MARKER = re.compile(rb"<!-- dsa-vault ([a-f0-9]{64}) -->")
SCRIPTS = {
    "sup": str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"),
    "sub": str.maketrans("0123456789i", "₀₁₂₃₄₅₆₇₈₉ᵢ"),
}


def natural_key(name):
    parts = [int(part) if part.isdigit() else part.casefold()
             for part in re.split(r"(\d+)", name)]
    return parts, name


def link(page, destination, label):
    relative = Path(os.path.relpath(destination, page.parent)).as_posix()
    label = label.replace("[", r"\[").replace("]", r"\]")
    return f"[{label}]({quote(relative, safe='/')})"


def read(source):
    return (REPO / source).read_text(encoding="utf-8-sig")


def code_block(code, language=""):
    width = max((len(run) for run in re.findall(r"`+", code)), default=0)
    fence = "`" * max(3, width + 1)
    newline = "" if code.endswith("\n") else "\n"
    return f"{fence}{language}\n{code}{newline}{fence}"


def statement(source):
    body = read(source)
    if re.match(r"\s*<h2\b", body, flags=re.IGNORECASE):
        # Inline code cannot render HTML exponents. Preserve them as characters.
        body = re.sub(r"<(sup|sub)>([-0-9i]+)</\1>",
                      lambda match: match[2].translate(SCRIPTS[match[1]]), body)
        body = markdownify(
            body, heading_style="ATX",
        )
        # Keep the provider title/link and difficulty below the note's heading.
        body = re.sub(r"^#{2,3} (.+)$", r"**\1**", body, count=2,
                      flags=re.MULTILINE)
    return body.strip()


def source_groups():
    result = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=REPO,
    )
    groups = defaultdict(set)
    for entry in result.decode("utf-8").split("\0"):
        source = Path(entry)
        suffix = source.suffix.lower()
        if (len(source.parts) >= 2 and source.parts[0] not in {"tools", VAULT.name}
                and suffix in LANGUAGES.keys() | DOCUMENTS
                and (REPO / source).is_file()):
            groups[source.parent].add(source)
    return groups


def problem_title(folder):
    return folder.name.replace("-", " ").title().replace("  ", " ").strip()


def problem_page(folder, page, files):
    title = problem_title(folder)
    parent = HOME if folder.parent == Path(".") else folder.parent / "_Index.md"
    parts = [
        f"# {title}",
        link(page, HOME, "Course home"),
        f"Repository folder: `{folder.as_posix()}`",
    ]
    if parent != HOME:
        parts[1] += f" · {link(page, parent, folder.parent.name)}"
    sources = sorted(files, key=lambda path: natural_key(path.name))
    for source in sources:
        suffix = source.suffix.lower()
        if suffix in DOCUMENTS:
            heading = "Problem statement" if source.name.lower() in {"readme.md", "p.md"} else source.name
            parts.append(f"## {heading}\n\n{statement(source)}")
    submissions = [source for source in sources if source.suffix.lower() in LANGUAGES]
    if submissions:
        parts.append("## Submissions")
    for source in submissions:
        language = LANGUAGES[source.suffix.lower()]
        parts.append(f"### {source.name}\n\n{code_block(read(source), language)}")
    return "\n\n".join(parts)


def build_pages(groups):
    pages = {}
    problem_paths = {}
    children = defaultdict(list)
    for folder, files in groups.items():
        page = folder / f"{folder.name}.md"
        parent = folder.parent
        if parent == Path("."):
            # A section with source files directly inside it also gets a reading note.
            page = folder / "Submissions.md"
            children[folder].append(("Submissions", page))
        else:
            children[parent].append((problem_title(folder), page))
        pages[page] = problem_page(folder, page, files)
        problem_paths[folder.as_posix()] = page
        while parent != Path("."):
            index = parent / "_Index.md"
            entry = (parent.name, index)
            if entry not in children[parent.parent]:
                children[parent.parent].append(entry)
            parent = parent.parent
        if folder.parent == Path("."):
            children[Path(".")].append((folder.name, folder / "_Index.md"))

    for folder, entries in children.items():
        page = HOME if folder == Path(".") else folder / "_Index.md"
        title = "DSA Revision Library" if page == HOME else folder.name
        lines = [f"# {title}", ""]
        if page == HOME:
            lines += [
                "Browse the repository sections below, or start from the topic index.",
                "",
                f'- {link(page, TOPICS, "LeetCode topic index")}',
                f'- {link(page, PROGRESS, "Review progress")}',
                f'- {link(page, PERSONAL, "My revision notes")}',
                "",
                "## Repository sections",
                "",
            ]
        else:
            parent = HOME if folder.parent == Path(".") else folder.parent / "_Index.md"
            lines += [link(page, parent, folder.parent.name or "Course home"), ""]
        for label, destination in sorted(set(entries), key=lambda item: natural_key(item[0])):
            lines.append(f"- {link(page, destination, label)}")
        pages[page] = "\n".join(lines)

    overview = read(Path("README.md")).partition("# LeetCode Topics")[2]
    overview = overview.partition("<!---LeetCode Topics End")[0]

    def local_topic_link(match):
        label, folder = match.groups()
        folder = folder.rstrip("/")
        destination = problem_paths.get(folder) or problem_paths.get(f"leet code/{folder}")
        return link(TOPICS, destination, label) if destination else match[0]

    overview = re.sub(
        r"\[([^\]]+)\]\(https://github\.com/[^)]+/tree/main/([^)]+)\)",
        local_topic_link,
        overview,
    )
    pages[TOPICS] = f'# LeetCode Topics\n\n{link(TOPICS, HOME, "Course home")}\n{overview}'
    return pages, problem_paths


def digest(data):
    return hashlib.sha256(data).hexdigest().encode("ascii")


def write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
        temporary.write(data)
        staging = Path(temporary.name)
    try:
        staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)


def update_progress(problem_paths):
    path = VAULT / PROGRESS
    if path.exists():
        progress = path.read_text(encoding="utf-8-sig")
    else:
        progress = (
            "# Review Progress\n\n"
            "Check off each problem after reviewing it. New problems appear at the bottom. "
            "Use **Continue here** to leave yourself a note about where to resume.\n\n"
            "## Continue here\n\n"
            "## Problems\n"
        )
    known = set(re.findall(r"(?m)^[-*] \[[ xX]\].*?\]\(([^)]+)\)", progress))
    additions = []
    for folder, page in sorted(problem_paths.items(), key=lambda item: natural_key(item[0])):
        if quote(page.as_posix(), safe="/") in known:
            continue
        section = " / ".join(Path(folder).parts[:-1])
        title = f"{section} / {problem_title(Path(folder))}" if section else problem_title(Path(folder))
        additions.append(f"- [ ] {link(PROGRESS, page, title)}")
    if additions or not path.exists():
        updated = "\n".join([progress.rstrip(), "", *additions]) + "\n"
        write_atomic(path, updated.encode("utf-8"))
    return len(additions)


def export(pages):
    updates = {}
    conflicts = []
    for page, markdown in pages.items():
        path = VAULT / page
        body = (markdown.rstrip() + "\n").encode("utf-8")
        data = b"<!-- dsa-vault " + digest(body) + b" -->\n" + body
        if path.exists():
            existing = path.read_bytes()
            if existing == data:
                continue
            marker, _, old_body = existing.replace(b"\r\n", b"\n").partition(b"\n")
            match = MARKER.fullmatch(marker)
            if not match or match[1] != digest(old_body):
                conflicts.append(page.as_posix())
                continue
        updates[path] = data
    if conflicts:
        names = "\n  ".join(conflicts)
        raise SystemExit(
            "These notes contain local changes. Move them elsewhere in the vault "
            f"before refreshing:\n  {names}"
        )

    for path, data in updates.items():
        write_atomic(path, data)
    personal = VAULT / PERSONAL
    if not personal.exists():
        previous = REPO / ".dsa-vault" / PERSONAL
        text = previous.read_text(encoding="utf-8-sig") if previous.is_file() else (
            "# My Revision Notes\n\nAdd your own notes here. Link back to a problem "
            "with Obsidian's note autocomplete.\n"
        )
        write_atomic(personal, text.encode("utf-8"))
    return len(updates)


if __name__ == "__main__":
    groups = source_groups()
    count = sum(source.suffix.lower() in LANGUAGES for files in groups.values() for source in files)
    pages, problem_paths = build_pages(groups)
    updated = export(pages)
    added = update_progress(problem_paths)
    print(f"{len(groups)} problem and pattern folders, {count} submissions, {updated} notes written.")
    print(f"{added} new problems added to Review Progress.")
    print(f"Open {VAULT} as a vault and start with {HOME}.")
