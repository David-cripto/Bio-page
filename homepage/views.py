import json

from django.shortcuts import render

from .profile_data import PROFILE


SITE_URL = PROFILE["site_url"].rstrip("/")
DEFAULT_DESCRIPTION = (
    f"{PROFILE['name']} is a {PROFILE['role']} at {PROFILE['short_affiliation']} working on "
    "generative models, diffusion models, optimal transport and distillation."
)


def _render(
    request, template, nav, *, title, description=DEFAULT_DESCRIPTION, image, card="summary", noindex=False, **extra
):
    """Render a page with the shared layout context (navigation state, SEO meta)."""
    context = {
        "profile": PROFILE,
        "nav": nav,
        "meta": {
            "title": title,
            "description": description,
            "url": f"{SITE_URL}{request.path_info}",
            "image": f"{SITE_URL}/static/{image}",
            "card": card,
            "noindex": noindex,
        },
        **extra,
    }
    return render(request, template, context)


def _person_json_ld(page_url, image_url):
    """schema.org description of the site owner, safe to inline in a <script> tag."""
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": PROFILE["name"],
        "jobTitle": PROFILE["role"],
        "affiliation": {
            "@type": "CollegeOrUniversity",
            "name": PROFILE["affiliation"],
            "url": PROFILE["links"]["mbzuai"],
        },
        "url": page_url,
        "image": image_url,
        "sameAs": [c["url"] for c in PROFILE["contacts"] if not c["url"].startswith("mailto:")],
    }
    text = json.dumps(data, indent=2)
    return text.replace("<", "\\u003C").replace(">", "\\u003E").replace("&", "\\u0026")


def home(request):
    image = "homepage/profile-400.jpg"
    return _render(
        request,
        "homepage/home.html",
        "home",
        title=PROFILE["name"],
        image=image,
        person_json_ld=_person_json_ld(f"{SITE_URL}/", f"{SITE_URL}/static/{image}"),
    )


def publications(request):
    return _render(
        request,
        "homepage/publications.html",
        "publications",
        title=f"Publications | {PROFILE['name']}",
        description=f"Publications by {PROFILE['name']}: papers, code and project pages.",
        image="homepage/profile-400.jpg",
    )


def blog_index(request):
    return _render(
        request,
        "homepage/blog_index.html",
        "blog",
        title=f"Blog | {PROFILE['name']}",
        description=f"Blog posts by {PROFILE['name']}.",
        image="homepage/profile-400.jpg",
    )


def idlm_blog(request):
    post = PROFILE["posts"][0]
    return _render(
        request,
        "homepage/idlm_blog.html",
        "blog",
        title=f"{post['title']} | {PROFILE['name']}",
        description="Blog post about few-step text generation with Inverse Distillation",
        image="homepage/blog/idlm-teaser-og.jpg",
        card="summary_large_image",
        post=post,
    )


def not_found(request, exception=None):
    response = _render(
        request,
        "homepage/404.html",
        None,
        title=f"Page not found | {PROFILE['name']}",
        description="This page does not exist.",
        image="homepage/profile-400.jpg",
        noindex=True,
    )
    response.status_code = 404
    return response
