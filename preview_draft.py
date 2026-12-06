#!/usr/bin/env python3
"""Render a Markdown draft using the blog's post template, without publishing it."""

import argparse
from datetime import datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from build import parse_post


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path, help="Markdown draft with post front matter")
    args = parser.parse_args()
    post = parse_post(args.draft)
    template = Environment(loader=FileSystemLoader("templates"), autoescape=True).get_template("post.html")
    html = template.render(
        title=post["title"], date=post["date_str"], date_formatted=post["date_formatted"],
        tags=post["tags"], excerpt=post["excerpt"], content=post["content"],
        use_mermaid='class="mermaid"' in post["content"], year=datetime.now().year,
    )
    output = args.draft.with_name(f"{args.draft.stem}-preview.html")
    output.write_text(html, encoding="utf-8")
    print(f"Generated {output}")


if __name__ == "__main__":
    main()
