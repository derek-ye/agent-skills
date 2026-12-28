#!/usr/bin/env python3
"""Read-only helper for the learning graph. Standard library only.

  graph.py outline [MAP]            ideas with statements and what they rest on
  graph.py neighbours NAME [-d N]   what an idea rests on and what it supports
  graph.py find WORD...             closest existing ideas (run before creating one)
  graph.py pending                  open learning goals for later
  graph.py lint                     broken links, duplicates, cycles, oversized notes

Add --vault PATH (anywhere on the line) to use a vault other than
~/Documents/Learning Vault.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

DEFAULT_VAULT = Path.home() / "Documents" / "Learning Vault"
LINK = re.compile(r"\[\[([^\]|#]+)")
WORD = re.compile(r"[a-z0-9]+")
NOT_PROSE = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`", re.S)
STOPWORDS = set("a an and are as at be by for from in is it of on or that the to with".split())


def links_in(text):
    """Wikilink targets, ignoring anything inside maths or code."""
    return [l.strip() for l in LINK.findall(NOT_PROSE.sub(" ", text))]


def stems(text):
    """Words cut to five letters so 'normalise' matches 'normalised'."""
    return {w[:5] for w in WORD.findall(text.lower()) if w not in STOPWORDS}

# Size limits. Past these, lint asks for a roll-up or a split.
MAX_EVIDENCE_LINES = 12
MAX_IDEA_LINES = 60
MAX_MAP_IDEAS = 150
MAX_SESSION_LINES = 300
MAX_STATEMENT_WORDS = 80


def key(name):
    return name.strip().lower()


def split_frontmatter(text):
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[4:end], text[end + 4:].lstrip("\n")
    return "", text


def aliases_of(frontmatter):
    out, in_list = [], False
    for line in frontmatter.splitlines():
        if line.startswith("aliases:"):
            rest = line[len("aliases:"):].strip()
            if rest.startswith("["):
                row = next(csv.reader([rest.strip()[1:-1]], skipinitialspace=True), [])
                out += [a.strip().strip("'") for a in row if a.strip()]
            in_list = not rest
        elif in_list and line.strip().startswith("- "):
            out.append(line.strip()[2:].strip().strip("\"'"))
        elif line.strip():
            in_list = False
    return out


def sections(body):
    """Split a note body into its opening text and its '## ' sections."""
    head, found, current = [], {}, None
    for line in body.splitlines():
        if line.startswith("## "):
            current = line[3:].strip().lower()
            found[current] = []
        elif current is None:
            head.append(line)
        else:
            found[current].append(line)
    return head, found


class Idea:
    def __init__(self, path):
        self.name = path.stem
        text = path.read_text(encoding="utf-8")
        self.lines = text.count("\n") + 1
        frontmatter, body = split_frontmatter(text)
        self.aliases = aliases_of(frontmatter)
        head, found = sections(body)
        self.statement = " ".join(l.strip() for l in head
                                  if l.strip() and l.strip() != "---" and not l.startswith("# "))
        # One bullet is one argument: its links are jointly required.
        self.chains = []
        for line in found.get("follows from", []):
            if line.strip().startswith("- "):
                links = links_in(line)
                if links:
                    self.chains.append(links)
        self.evidence = [l.strip() for l in found.get("evidence", []) if l.strip().startswith("- ")]


class Vault:
    def __init__(self, root):
        self.root = root
        if not (root / "Graph").is_dir():
            sys.exit(f"No Graph folder in {root}")
        self.ideas = {key(p.stem): Idea(p) for p in sorted((root / "Graph").glob("*.md"))}
        self.by_alias = {}
        for idea in self.ideas.values():
            for alias in idea.aliases:
                self.by_alias.setdefault(key(alias), idea)
        self.maps = {}
        for path in sorted((root / "Maps").glob("*.md")):
            self.maps[path.stem] = links_in(path.read_text(encoding="utf-8"))

    def get(self, name):
        return self.ideas.get(key(name)) or self.by_alias.get(key(name))

    def supports(self, idea):
        return [o for o in self.ideas.values()
                if any(self.get(p) is idea for chain in o.chains for p in chain)]


def describe(vault, idea):
    line = f"{idea.name}: {idea.statement or '(no statement)'}"
    if idea.chains:
        line += "\n    <- " + " | ".join(" + ".join(c) for c in idea.chains)
    if idea.evidence:
        line += "\n    latest: " + idea.evidence[-1][2:]
    return line


def show_pending(root):
    path = root / "Pending.md"
    if not path.resolve().is_relative_to(root.resolve()):
        sys.exit("Pending list outside the vault")
    if not path.exists():
        return
    seen = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("- [ ] "):
            goal = line[6:].strip()
            normalized = " ".join(goal.casefold().split())
            if normalized and normalized not in seen:
                print(goal)
                seen.add(normalized)


def cmd_outline(vault, args):
    wanted = [m for m in vault.maps if not args.map or key(m) == key(args.map)]
    if args.map and not wanted:
        sys.exit(f"No map named {args.map}. Maps: {', '.join(vault.maps) or 'none'}")
    listed = set()
    for name in wanted:
        print(f"# {name}")
        for link in vault.maps[name]:
            idea = vault.get(link)
            if idea:
                listed.add(idea.name)
                print("- " + describe(vault, idea))
        print()
    if not args.map:
        loose = [i for i in vault.ideas.values()
                 if not any(vault.get(l) is i for links in vault.maps.values() for l in links)]
        if loose:
            print("# Not in any map")
            for idea in loose:
                print("- " + describe(vault, idea))


def walk(vault, idea, step, depth, indent, seen):
    for other, label in step(idea):
        mark = "" if other.name not in seen else " (shown above)"
        print(f"{'  ' * indent}- {other.name}{label}: {other.statement}{mark}")
        if depth > 1 and other.name not in seen:
            seen.add(other.name)
            walk(vault, other, step, depth - 1, indent + 1, seen)


def cmd_neighbours(vault, args):
    idea = vault.get(" ".join(args.name))
    if not idea:
        sys.exit(f"No idea named {' '.join(args.name)!r}. Try: graph.py find {' '.join(args.name)}")
    print(f"{idea.name}: {idea.statement}")
    if idea.aliases:
        print("Also written as: " + "; ".join(idea.aliases))

    def premises(i):
        out = []
        for n, chain in enumerate(i.chains, 1):
            tag = f" [argument {n}]" if len(i.chains) > 1 else ""
            out += [(vault.get(p), tag) for p in chain if vault.get(p)]
        return out

    print("\nRests on:")
    walk(vault, idea, premises, args.depth, 1, {idea.name})
    print("\nSupports:")
    walk(vault, idea, lambda i: [(o, "") for o in vault.supports(i)], args.depth, 1, {idea.name})
    print(f"\nEvidence ({len(idea.evidence)} lines):")
    for line in idea.evidence[-5:]:
        print("  " + line)


def cmd_find(vault, args):
    terms = stems(" ".join(args.words))
    scored = []
    for idea in vault.ideas.values():
        title = stems(" ".join([idea.name] + idea.aliases))
        body = stems(idea.statement)
        score = 2 * len(terms & title) + len(terms & body)
        if score:
            scored.append((score, idea))
    if not scored:
        print("No matching ideas.")
    for score, idea in sorted(scored, key=lambda s: (-s[0], s[1].name))[:8]:
        print(f"[{score}] {describe(vault, idea)}")


def find_cycle(vault):
    state = {}

    def visit(idea, trail):
        state[idea.name] = 1
        for chain in idea.chains:
            for link in chain:
                nxt = vault.get(link)
                if not nxt:
                    continue
                if state.get(nxt.name) == 1:
                    return trail + [idea.name, nxt.name]
                if nxt.name not in state:
                    found = visit(nxt, trail + [idea.name])
                    if found:
                        return found
        state[idea.name] = 2
        return None

    for idea in vault.ideas.values():
        if idea.name not in state:
            found = visit(idea, [])
            if found:
                return found[found.index(found[-1]):]
    return None


def cmd_lint(vault, args):
    errors, warnings = [], []
    notes = {}
    for path in vault.root.rglob("*.md"):
        if ".obsidian" in path.parts:
            continue
        if key(path.stem) in notes:
            errors.append(f"Two notes share the name {path.stem!r}: {notes[key(path.stem)]} and {path.relative_to(vault.root)}")
        notes[key(path.stem)] = path.relative_to(vault.root)

    names = set(notes) | set(vault.by_alias)
    for path in vault.root.rglob("*.md"):
        if ".obsidian" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for link in links_in(text):
            if key(link) not in names:
                errors.append(f"{path.relative_to(vault.root)}: link to missing note [[{link.strip()}]]")
        if path.parent.name == "Sessions" and text.count("\n") + 1 > MAX_SESSION_LINES:
            warnings.append(f"{path.relative_to(vault.root)}: over {MAX_SESSION_LINES} lines. Close it with a summary and continue in a new session note.")

    seen_alias = {}
    for idea in vault.ideas.values():
        where = f"Graph/{idea.name}.md"
        if not idea.statement:
            errors.append(f"{where}: no statement before the first heading")
        elif len(idea.statement.split()) > MAX_STATEMENT_WORDS:
            warnings.append(f"{where}: statement is over {MAX_STATEMENT_WORDS} words. It probably holds more than one idea; split it.")
        for alias in idea.aliases:
            other = vault.ideas.get(key(alias)) or seen_alias.get(key(alias))
            if other and other is not idea:
                errors.append(f"{where}: alias {alias!r} is also {other.name!r}. Merge the two notes or drop the alias.")
            seen_alias[key(alias)] = idea
        for chain in idea.chains:
            if any(vault.get(p) is idea for p in chain):
                errors.append(f"{where}: lists itself under Follows from")
            for link in chain:
                if key(link) in notes and not vault.get(link):
                    errors.append(f"{where}: Follows from links to [[{link}]], which is not an idea note")
        if len(idea.evidence) > MAX_EVIDENCE_LINES:
            warnings.append(f"{where}: {len(idea.evidence)} evidence lines. Roll the oldest into one summary line, keeping the last {MAX_EVIDENCE_LINES // 2}.")
        if idea.lines > MAX_IDEA_LINES:
            warnings.append(f"{where}: {idea.lines} lines. An idea note should stay short; move detail to the session note.")
        if not any(vault.get(l) is idea for links in vault.maps.values() for l in links):
            warnings.append(f"{where}: not listed in any map. Add it to its topic's map.")

    for name, links in vault.maps.items():
        count = sum(1 for l in links if vault.get(l))
        if count > MAX_MAP_IDEAS:
            warnings.append(f"Maps/{name}.md: {count} ideas. Split it into narrower maps.")

    cycle = find_cycle(vault)
    if cycle:
        errors.append("Circular reasoning: " + " -> ".join(cycle))

    for line in errors:
        print("ERROR  " + line)
    for line in warnings:
        print("WARN   " + line)
    print(f"{len(vault.ideas)} ideas, {len(vault.maps)} maps, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--vault", type=Path, default=argparse.SUPPRESS)
    parser.add_argument("--vault", type=Path, default=DEFAULT_VAULT)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("outline", parents=[common])
    p.add_argument("map", nargs="?")
    p = sub.add_parser("neighbours", parents=[common])
    p.add_argument("name", nargs="+")
    p.add_argument("-d", "--depth", type=int, default=2)
    p = sub.add_parser("find", parents=[common])
    p.add_argument("words", nargs="+")
    sub.add_parser("lint", parents=[common])
    sub.add_parser("pending", parents=[common])
    args = parser.parse_args()
    root = args.vault.expanduser()
    if args.command == "pending":
        if not (root / "Graph").is_dir():
            parser.error("Learning vault unavailable")
        return show_pending(root)
    vault = Vault(root)
    handler = {"outline": cmd_outline, "neighbours": cmd_neighbours, "find": cmd_find, "lint": cmd_lint}
    sys.exit(handler[args.command](vault, args) or 0)


if __name__ == "__main__":
    main()
