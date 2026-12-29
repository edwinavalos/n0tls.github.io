#!/usr/bin/env python3
"""
Static blog generator for GitHub Pages
Converts markdown posts to HTML using Jinja2 templates
"""

import re
import shutil
import subprocess
import xml.sax.saxutils as saxutils
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
import markdown
from jinja2 import Environment, FileSystemLoader
import yaml

# Directories
POSTS_DIR = Path("posts")
TEMPLATES_DIR = Path("templates")
OUTPUT_DIR = Path("site")
TAG_DIR = OUTPUT_DIR / "tag"

# Ensure output directories exist
OUTPUT_DIR.mkdir(exist_ok=True)
TAG_DIR.mkdir(exist_ok=True)


def get_first_commit_time(filepath):
    """Return the datetime of the first git commit that added this file.
    Falls back to mtime for files not yet committed (e.g. during local dev)."""
    result = subprocess.run(
        ['git', 'log', '--diff-filter=A', '--format=%ai', '--', str(filepath)],
        capture_output=True, text=True
    )
    date_str = result.stdout.strip()
    if date_str:
        return datetime.fromisoformat(date_str)
    return datetime.fromtimestamp(filepath.stat().st_mtime, tz=timezone.utc)


def parse_post(filepath):
    """Parse a markdown post with YAML front matter"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract front matter
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', content, re.DOTALL)
    if not match:
        raise ValueError(f"No front matter found in {filepath}")

    front_matter = yaml.safe_load(match.group(1))
    markdown_content = match.group(2)

    # Convert markdown to HTML
    md = markdown.Markdown(extensions=['fenced_code', 'codehilite', 'tables', 'nl2br'])
    html_content = md.convert(markdown_content)
    # Render mermaid fenced blocks as <pre class="mermaid"> instead of <code>
    html_content = re.sub(
        r'<code class="language-mermaid">(.*?)</code>',
        lambda m: f'<pre class="mermaid">{m.group(1)}</pre>',
        html_content, flags=re.DOTALL
    )

    # Extract metadata
    title = front_matter.get('title', 'Untitled')
    date_str = front_matter.get('date', '')
    tags = front_matter.get('tags', [])
    excerpt = front_matter.get('excerpt', '')

    # Posts tagged "image" get a preview of their first image in listings
    tag_list = tags if isinstance(tags, list) else [tags] if tags else []
    preview_image = None
    if 'image' in tag_list:
        img = re.search(r'<img[^>]*>', html_content)
        if img:
            src = re.search(r'src="([^"]+)"', img.group(0))
            alt = re.search(r'alt="([^"]*)"', img.group(0))
            preview_image = {'src': src.group(1), 'alt': alt.group(1) if alt else title}

    # Parse date
    if isinstance(date_str, str):
        date = datetime.strptime(date_str, '%Y-%m-%d')
    else:
        date = date_str

    # Generate URL from filename
    filename = filepath.stem
    url = f"/{filename}.html"

    return {
        'title': title,
        'date': date,
        'date_str': date.strftime('%Y-%m-%d'),
        'date_formatted': date.strftime('%B %d, %Y'),
        'created_at': get_first_commit_time(filepath),
        'tags': tag_list,
        'excerpt': excerpt,
        'preview_image': preview_image,
        'content': html_content,
        'url': url,
        'filename': filename,
        'filepath': filepath
    }


def generate_rss(posts, output_file='feed.xml'):
    """Generate RSS feed"""
    rss_items = []

    for post in posts[:10]:  # Latest 10 posts
        item = f"""
    <item>
        <title>{saxutils.escape(post['title'])}</title>
        <link>https://n0tls.com{post['url']}</link>
        <guid>https://n0tls.com{post['url']}</guid>
        <pubDate>{post['date'].strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>
        <description>{saxutils.escape(post['excerpt'])}</description>
    </item>"""
        rss_items.append(item)

    rss_feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
    <channel>
        <title>n0tls</title>
        <link>https://n0tls.com</link>
        <description>Personal blog by n0tls</description>
        <language>en-us</language>
        <atom:link href="https://n0tls.com/feed.xml" rel="self" type="application/rss+xml"/>
        {''.join(rss_items)}
    </channel>
</rss>"""

    with open(OUTPUT_DIR / output_file, 'w', encoding='utf-8') as f:
        f.write(rss_feed)

    print(f"✓ Generated {output_file}")


def main():
    """Main build process"""
    # Setup Jinja2
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)), autoescape=True)

    # Get all markdown files
    post_files = sorted(POSTS_DIR.glob("*.md"), reverse=True)

    if not post_files:
        print("No posts found in posts/ directory")
        return

    # Parse all posts
    posts = []
    for post_file in post_files:
        try:
            post = parse_post(post_file)
            posts.append(post)
            print(f"✓ Parsed: {post['title']}")
        except Exception as e:
            print(f"✗ Error parsing {post_file}: {e}")
            continue

    # Sort posts by first commit time (newest first)
    posts.sort(key=lambda p: p['created_at'], reverse=True)

    sitemap_paths = {"/", "/projects.html", "/transcripts.html"}

    # Generate individual post pages
    post_template = env.get_template('post.html')
    for post in posts:
        html = post_template.render(
            title=post['title'],
            date=post['date_str'],
            date_formatted=post['date_formatted'],
            tags=post['tags'],
            excerpt=post['excerpt'],
            content=post['content'],
            use_mermaid='class="mermaid"' in post['content'],
            year=datetime.now().year
        )

        output_file = OUTPUT_DIR / f"{post['filename']}.html"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)

        sitemap_paths.add(post["url"])
        print(f"✓ Generated: {output_file}")

    # Generate standalone Markdown pages without adding them to the post index or RSS
    for page_file in sorted(Path("pages").glob("*.md")):
        page = parse_post(page_file)
        html = post_template.render(
            title=page['title'], excerpt=page['excerpt'], content=page['content'],
            static_page=True, use_mermaid='class="mermaid"' in page['content'],
            year=datetime.now().year,
        )
        output_file = OUTPUT_DIR / f"{page['filename']}.html"
        output_file.write_text(html, encoding='utf-8')
        sitemap_paths.add(page["url"])
        print(f"✓ Generated: {output_file}")

    # Generate index page
    index_template = env.get_template('index.html')
    html = index_template.render(
        posts=posts,
        year=datetime.now().year
    )

    with open(OUTPUT_DIR / 'index.html', 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"✓ Generated: index.html")

    # Generate tag pages
    tags_dict = {}
    for post in posts:
        for tag in post['tags']:
            if tag not in tags_dict:
                tags_dict[tag] = []
            tags_dict[tag].append(post)

    tag_template = env.get_template('tag.html')
    for tag, tag_posts in tags_dict.items():
        html = tag_template.render(
            tag=tag,
            posts=tag_posts,
            year=datetime.now().year
        )

        output_file = TAG_DIR / f"{tag}.html"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)

        sitemap_paths.add(f"/tag/{tag}.html")
        print(f"✓ Generated: tag/{tag}.html")

    # Generate RSS feed
    generate_rss(posts)

    # Copy static assets into output directory
    if Path("css").exists():
        shutil.copytree("css", OUTPUT_DIR / "css", dirs_exist_ok=True)
        print("✓ Copied css/")

    if Path("CNAME").exists():
        shutil.copy("CNAME", OUTPUT_DIR / "CNAME")
        print("✓ Copied CNAME")

    if Path("images").exists():
        shutil.copytree("images", OUTPUT_DIR / "images", dirs_exist_ok=True)
        print("✓ Copied images/")

    if Path("downloads").exists():
        shutil.copytree("downloads", OUTPUT_DIR / "downloads", dirs_exist_ok=True)

    if Path("transcripts").exists():
        shutil.copytree("transcripts", OUTPUT_DIR / "transcripts", dirs_exist_ok=True)
        print("✓ Copied transcripts/")

    # Generate transcripts listing page
    transcripts_template = env.get_template("transcripts.html")
    transcripts_html = transcripts_template.render(year=datetime.now().year)
    with open(OUTPUT_DIR / "transcripts.html", "w", encoding="utf-8") as f:
        f.write(transcripts_html)
    print("✓ Generated: transcripts.html")

    # Generate projects page
    projects_template = env.get_template("projects.html")
    projects_html = projects_template.render(year=datetime.now().year)
    with open(OUTPUT_DIR / "projects.html", "w", encoding="utf-8") as f:
        f.write(projects_html)
    print("✓ Generated: projects.html")

    # List only pages generated from current sources, not stale build artifacts.
    if Path("transcripts").exists():
        sitemap_paths.update(f"/{path.as_posix()}" for path in Path("transcripts").rglob("*.html"))
    entries = "\n".join(
        f"  <url><loc>{saxutils.escape('https://n0tls.com' + quote(path, safe='/'))}</loc></url>"
        for path in sorted(sitemap_paths)
    )
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               f'{entries}\n</urlset>\n')
    (OUTPUT_DIR / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    shutil.copy("robots.txt", OUTPUT_DIR / "robots.txt")
    print("✓ Generated sitemap.xml and copied robots.txt")

    print(f"\n✓ Build complete! Generated {len(posts)} posts, {len(tags_dict)} tag pages, and RSS feed.")


if __name__ == '__main__':
    main()
