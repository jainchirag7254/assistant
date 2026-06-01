"""
export_codebase.py
------------------
Dumps your ENTIRE project into one clean text file for AI context sharing.
Run from inside your project folder:
    python export_codebase.py

Or point it at a specific folder:
    python export_codebase.py C:/Users/Chirag/Music/ARIA assistant/ARIA
"""

import os
import sys

# ─────────────────────────────────────────────
#  WHAT TO SKIP  (folders)
# ─────────────────────────────────────────────
SKIP_DIRS = {
    ".git",
    "__pycache__",
    "venv", "env", "ENV", ".venv",
    "build", "dist", "downloads", "eggs", ".eggs",
    "lib", "lib64", "parts", "sdist", "var", "wheels",
    "pip-wheel-metadata",
    ".vscode", ".idea",
    "logs",
    ".pytest_cache",
    "htmlcov",
    "node_modules",
    ".next",
    # project-specific
    "memory/backup",
    "skills/temporary",
    "frontend/node_modules",
    "frontend/.next",
    "frontend/dist",
}

# ─────────────────────────────────────────────
#  WHAT TO SKIP  (file extensions — true binaries)
# ─────────────────────────────────────────────
SKIP_EXTENSIONS = {
    # images
    ".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".bmp", ".tiff", ".svg",
    # audio / video
    ".mp3", ".mp4", ".wav", ".ogg", ".avi", ".mov", ".mkv",
    # archives
    ".zip", ".tar", ".gz", ".rar", ".7z",
    # compiled / binary
    ".exe", ".dll", ".so", ".dylib", ".bin", ".pyc", ".pyd", ".pyo",
    # docs / fonts
    ".pdf", ".ttf", ".otf", ".woff", ".woff2",
    # db
    ".db", ".sqlite", ".sqlite3",
}

# ─────────────────────────────────────────────
#  WHAT TO SKIP  (exact filenames)
# ─────────────────────────────────────────────
SKIP_FILES = {
    ".env",
    ".env.local",
    "secrets.json",
    "package-lock.json",
    "yarn.lock",
    ".DS_Store",
    "Thumbs.db",
    ".installed.cfg",
    "MANIFEST",
}

OUTPUT_FILENAME = "codebase_context.txt"
THIS_SCRIPT = os.path.basename(__file__)


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def should_skip_dir(dirpath: str, root: str) -> bool:
    rel = os.path.relpath(dirpath, root).replace("\\", "/")
    basename = os.path.basename(dirpath)
    if basename in SKIP_DIRS:
        return True
    for skip in SKIP_DIRS:
        if rel == skip or rel.startswith(skip + "/"):
            return True
    return False


def should_skip_file(filepath: str) -> bool:
    name = os.path.basename(filepath)
    ext = os.path.splitext(name)[1].lower()

    if name == THIS_SCRIPT:
        return True
    if name == OUTPUT_FILENAME:
        return True
    if name in SKIP_FILES:
        return True
    if ext in SKIP_EXTENSIONS:
        return True

    # skip .env.anything  (but allow .env.example)
    if name.startswith(".env.") and "example" not in name.lower():
        return True

    return False


def read_file_safe(filepath: str) -> str:
    """Try to read as UTF-8, fallback to latin-1, mark as binary if neither works."""
    for enc in ("utf-8", "utf-8-sig", "latin-1", "cp1252"):
        try:
            with open(filepath, "r", encoding=enc) as f:
                return f.read()
        except (UnicodeDecodeError, PermissionError):
            continue
    return "[BINARY OR UNREADABLE FILE — SKIPPED]"


def collect_files(root: str):
    """Walk directory and return sorted list of (relative_path, absolute_path)."""
    collected = []
    for dirpath, dirnames, filenames in os.walk(root):
        # Prune excluded dirs in-place so os.walk doesn't descend into them
        dirnames[:] = [
            d for d in dirnames
            if not should_skip_dir(os.path.join(dirpath, d), root)
        ]
        dirnames.sort()

        for fname in sorted(filenames):
            abs_path = os.path.join(dirpath, fname)
            if should_skip_file(abs_path):
                continue
            rel_path = os.path.relpath(abs_path, root).replace("\\", "/")
            collected.append((rel_path, abs_path))

    return collected


def build_tree(files):
    """Build an ASCII directory tree from the list of relative paths."""
    tree = {}
    for rel, _ in files:
        parts = rel.split("/")
        node = tree
        for part in parts[:-1]:
            node = node.setdefault(part + "/", {})
        node[parts[-1]] = None  # leaf

    lines = []

    def render(node, prefix=""):
        items = sorted(node.keys(), key=lambda x: (node[x] is None, x))
        for i, key in enumerate(items):
            connector = "└── " if i == len(items) - 1 else "├── "
            lines.append(prefix + connector + key)
            if node[key] is not None:
                extension = "    " if i == len(items) - 1 else "│   "
                render(node[key], prefix + extension)

    render(tree)
    return "\n".join(lines)


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    root = os.path.abspath(root)
    output_path = os.path.join(root, OUTPUT_FILENAME)

    print(f"\n🚀  Scanning : {root}")
    print(f"📄  Output   : {output_path}\n")

    files = collect_files(root)

    with open(output_path, "w", encoding="utf-8") as out:

        # ── Header ──────────────────────────────
        out.write("=" * 80 + "\n")
        out.write("  FULL CODEBASE CONTEXT EXPORT\n")
        out.write(f"  Project : {root}\n")
        out.write(f"  Files   : {len(files)}\n")
        out.write("=" * 80 + "\n\n")
        out.write(
            "This file contains the complete source code of the project.\n"
            "Binary files, virtual environments, secrets, and caches are excluded.\n"
            ".env.example IS included so the AI understands configuration.\n\n"
        )

        # ── Directory Tree ───────────────────────
        out.write("=" * 80 + "\n")
        out.write("  DIRECTORY TREE\n")
        out.write("=" * 80 + "\n\n")
        out.write(build_tree(files))
        out.write("\n\n")

        # ── File Contents ────────────────────────
        out.write("=" * 80 + "\n")
        out.write("  FILE CONTENTS\n")
        out.write("=" * 80 + "\n\n")

        for rel, abs_path in files:
            out.write("#" * 80 + "\n")
            out.write(f"# FILE: {rel}\n")
            out.write("#" * 80 + "\n\n")

            content = read_file_safe(abs_path)
            out.write(content)

            if not content.endswith("\n"):
                out.write("\n")
            out.write("\n\n")

            print(f"  ✅  {rel}")

        # ── Footer ───────────────────────────────
        out.write("=" * 80 + "\n")
        out.write(f"  END OF EXPORT  —  {len(files)} files\n")
        out.write("=" * 80 + "\n")

    size_kb = os.path.getsize(output_path) / 1024
    print(f"\n✅  Done!")
    print(f"   Files   : {len(files)}")
    print(f"   Output  : {output_path}")
    print(f"   Size    : {size_kb:.1f} KB\n")


if __name__ == "__main__":
    main()