import hashlib
import os
import re
from functools import lru_cache

from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.utils.html import conditional_escape, format_html
from django.utils.safestring import mark_safe

from homepage.icons import FILLED, ICONS


register = template.Library()


@register.filter
def highlight_author(authors, author_name):
    escaped_authors = conditional_escape(authors or "")
    escaped_name = conditional_escape(author_name or "")
    if not escaped_name:
        return escaped_authors

    pattern = re.compile(rf"{re.escape(str(escaped_name))}\*?")

    def replace_author(match):
        return f'<span class="author-highlight">{match.group(0)}</span>'

    highlighted = pattern.sub(replace_author, str(escaped_authors))
    return mark_safe(highlighted)


@register.simple_tag
def icon(name, extra_class=""):
    """Inline SVG icon by name (see homepage/icons.py)."""
    body = ICONS.get(name)
    if body is None:
        return ""
    classes = f"icon icon--{name}"
    if name in FILLED:
        classes += " icon--filled"
    if extra_class:
        classes += f" {extra_class}"
    return format_html(
        '<svg class="{}" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">{}</svg>',
        classes,
        mark_safe(body),
    )


@lru_cache(maxsize=None)
def _digest(path, mtime):
    with open(path, "rb") as handle:
        return hashlib.md5(handle.read()).hexdigest()[:10]


@register.simple_tag
def asset(path):
    """Static URL plus a short content hash, so browsers fetch new versions.

    Replaces the hand-maintained ``?v=...`` strings: the hash changes exactly
    when the file changes.
    """
    url = static(path)
    absolute = finders.find(path)
    if not absolute:
        return url
    separator = "&" if "?" in url else "?"
    return f"{url}{separator}v={_digest(absolute, os.path.getmtime(absolute))}"
