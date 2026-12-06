PROFILE = {
    # Theme a first-time visitor sees: "dark", "light" or "system" (follow the
    # visitor's OS setting). The header toggle always works and is remembered.
    "default_theme": "light",
    # Public address of the site, used for canonical and social-preview links.
    "site_url": "https://david-cripto.github.io/Bio-page",
    "name": "David Li",
    "role": "PhD Student",
    "affiliation": "Mohamed bin Zayed University of Artificial Intelligence",
    "short_affiliation": "MBZUAI",
    "email": "David.Li@mbzuai.ac.ae",
    "email_domain": "mbzuai.ac.ae",
    "citation_count": 19,
    "research_focus": [
        "machine learning",
        "generative modeling",
        "optimal transport",
        "diffusion models",
        "distillation",
    ],
    "links": {
        "email": "mailto:David.Li@mbzuai.ac.ae",
        "mbzuai": "https://mbzuai.ac.ae/",
        "scholar": "https://scholar.google.com/citations?hl=en&user=L88Qc4YAAAAJ",
        "linkedin": "https://www.linkedin.com/in/david-li-ab07b332b/",
        "x": "https://x.com/LiDavid2002",
        "telegram": "https://t.me/LiSearch",
        "youtube": "https://www.youtube.com/@davidli2272",
    },
    "supervisors": [
        {
            "name": "Eric Moulines",
            "title": "Professor of Machine Learning, MBZUAI",
            "url": "https://mbzuai.ac.ae/study/faculty/professor-eric-moulines/",
        },
        {
            "name": "Maxim Panov",
            "title": "Assistant Professor of Machine Learning, MBZUAI",
            "url": "https://mbzuai.ac.ae/study/faculty/maxim-panov/",
        },
        {
            "name": "Alexander Korotin",
            "title": "Researcher in generative AI and optimal transport",
            "url": "https://akorotin.netlify.app/",
        },
    ],
    "contacts": [
        {
            "label": "Email",
            "icon": "mail",
            "value": "David.Li@mbzuai.ac.ae",
            "url": "mailto:David.Li@mbzuai.ac.ae",
        },
        {
            "label": "Google Scholar",
            "icon": "scholar",
            "value": "L88Qc4YAAAAJ",
            "url": "https://scholar.google.com/citations?hl=en&user=L88Qc4YAAAAJ",
        },
        {
            "label": "LinkedIn",
            "icon": "linkedin",
            "value": "david-li-ab07b332b",
            "url": "https://www.linkedin.com/in/david-li-ab07b332b/",
        },
        {
            "label": "X",
            "icon": "x",
            "value": "@LiDavid2002",
            "url": "https://x.com/LiDavid2002",
        },
        {
            "label": "Telegram",
            "icon": "telegram",
            "value": "LiSearch",
            "url": "https://t.me/LiSearch",
        },
        {
            "label": "YouTube",
            "icon": "youtube",
            "value": "@davidli2272",
            "url": "https://www.youtube.com/@davidli2272",
        },
    ],
    "intro": (
        "My name is David Li and I am a first-year PhD student at MBZUAI. "
        "My research interests are mainly in generative models, diffusion models, "
        "optimal transport, and related areas of machine learning. I am especially "
        "interested in making diffusion models faster through distillation approaches."
    ),
    "community": {
        "title": "LiSearch",
        "text": (
            "I created LiSearch for people who want to understand generative model papers "
            "through discussion. I share short paper notes, highlight key ideas, and invite "
            "researchers, students, and enthusiasts to continue the conversation in Telegram "
            "comments. Session recordings are published on YouTube, and I will be glad to "
            "see you there."
        ),
        "links": [
            {
                "label": "Telegram",
                "url": "https://t.me/LiSearch",
            },
            {
                "label": "YouTube",
                "url": "https://www.youtube.com/@davidli2272",
            },
        ],
    },
    "news": [
        {
            "date": "May 2026",
            "text": "Uncertainty Quantification for Large Language Diffusion Models appeared as an arXiv preprint.",
            "url": "https://arxiv.org/abs/2605.14570",
        },
        {
            "date": "2026",
            "text": "IDLM: Inverse-distilled Diffusion Language Models and One-Step Residual Shifting Diffusion are listed as ICML 2026 works on Google Scholar.",
            "url": "https://arxiv.org/abs/2602.19066",
        },
        {
            "date": "2026",
            "text": "Diffusion and adversarial Schrodinger bridges and Universal Inverse Distillation are listed as ICLR 2026 works.",
            "url": "https://arxiv.org/abs/2410.02601",
        },
        {
            "date": "2025",
            "text": "Inverse Bridge Matching Distillation appeared at ICML 2025.",
            "url": "https://openreview.net/pdf?id=UCJSF6Vt0C",
        },
    ],
    "selected_work": [
        {
            "title": "IDLM: Inverse-distilled Diffusion Language Models",
            "description": "Framework that distills diffusion language models into few-step generators while preserving entropy and generative perplexity.",
            "venue": "ICML 2026",
            "url": "https://david-cripto.github.io/idlm-project-page/",
        },
        {
            "title": "Inverse Bridge Matching Distillation",
            "description": "A distillation objective for diffusion bridge models that accelerates image-to-image generation from hundreds of teacher steps to a few student steps.",
            "venue": "ICML 2025",
            "url": "https://openreview.net/pdf?id=UCJSF6Vt0C",
        },
        {
            "title": "Universal Inverse Distillation for Matching Models with Real-Data Supervision",
            "description": "A universal inverse distillation framework that incorporates real data into matching-model distillation without GAN training.",
            "venue": "ICLR 2026",
            "award": "Oral",
            "url": "https://arxiv.org/abs/2509.22459",
        },
    ],
    "papers": [
        {
            "title": "Uncertainty Quantification for Large Language Diffusion Models",
            "badge": "Preprint",
            "kind": "preprint",
            "authors": "Artem Vazhentsev, Vladislav Smirnov, David Li, Maxim Panov, Timothy Baldwin, Artem Shelmanov",
            "venue": "arXiv preprint arXiv:2605.14570",
            "year": "2026",
            "citations": "",
            "url": "https://arxiv.org/abs/2605.14570",
            "summary": "Studies zero-shot uncertainty signals for large language diffusion models by using information from iterative denoising.",
        },
        {
            "title": "IDLM: Inverse-distilled Diffusion Language Models",
            "badge": "ICML 2026",
            "kind": "conference",
            "authors": "David Li*, Nikita Gushchin*, Dmitry Abulkhanov, Eric Moulines, Ivan Oseledets, Maxim Panov, Alexander Korotin",
            "venue": "The 43rd International Conference on Machine Learning (ICML 2026)",
            "year": "2026",
            "citations": "1",
            "title_url": "https://david-cripto.github.io/idlm-project-page/",
            "url": "https://arxiv.org/abs/2602.19066",
            "code_url": "https://github.com/David-cripto/IDLM",
            "webpage_url": "https://david-cripto.github.io/idlm-project-page/",
            "summary": "Extends inverse distillation to discrete token spaces for diffusion language models, targeting 4x to 64x fewer inference steps.",
        },
        {
            "title": "One-Step Residual Shifting Diffusion for Image Super-Resolution via Distillation",
            "badge": "ICML 2026",
            "kind": "conference",
            "authors": "Daniil Selikhanovych*, David Li*, Aleksei Leonov*, Nikita Gushchin*, Sergei Kushneriuk, Alexander Filippov, Evgeny Burnaev, Iaroslav Koshelev, Alexander Korotin",
            "venue": "The 43rd International Conference on Machine Learning (ICML 2026)",
            "year": "2026",
            "citations": "4",
            "url": "https://arxiv.org/abs/2503.13358",
            "summary": "Distills ResShift-style super-resolution diffusion into a single-step restoration model with competitive perceptual quality and lower memory cost.",
        },
        {
            "title": "Universal Inverse Distillation for Matching Models with Real-Data Supervision (No GANs)",
            "badge": "ICLR 2026",
            "kind": "conference",
            "award": "Oral",
            "authors": "Nikita Kornilov*, David Li*, Tikhon Mavrin*, Aleksei Leonov, Nikita Gushchin, Evgeny Burnaev, Iaroslav Koshelev, Alexander Korotin",
            "venue": "The 14th International Conference on Learning Representations (ICLR 2026, Oral)",
            "year": "2026",
            "citations": "2",
            "url": "https://arxiv.org/abs/2509.22459",
            "code_url": "https://github.com/David-cripto/RealUID",
            "summary": "Introduces RealUID, a universal distillation framework for matching models that uses real-data supervision without adversarial training.",
        },
        {
            "title": "Diffusion and adversarial Schrodinger bridges via iterative proportional Markovian fitting",
            "badge": "ICLR 2026",
            "kind": "conference",
            "authors": "Sergei Kholkin*, Grigoriy Ksenofontov*, David Li*, Nikita Kornilov*, Nikita Gushchin*, Alexandra Suvorikova, Alexey Kroshnin, Evgeny Burnaev, Alexander Korotin",
            "venue": "The 14th International Conference on Learning Representations (ICLR 2026)",
            "year": "2026",
            "citations": "5",
            "url": "https://arxiv.org/abs/2410.02601",
            "code_url": "https://github.com/gregkseno/ipmf",
            "summary": "Connects iterative Markovian fitting with iterative proportional fitting for solving Schrodinger bridge problems.",
        },
        {
            "title": "Accelerating Diffusion Language Models via Inverse Distillation",
            "badge": "ICLR 2026 Workshop",
            "kind": "workshop",
            "award": "Oral",
            "authors": "David Li*, Nikita Gushchin*, Dmitry Abulkhanov, Eric Moulines, Ivan Oseledets, Maxim Panov, Alexander Korotin",
            "venue": "ReALM-GEN Workshop at ICLR 2026 (Oral)",
            "year": "2026",
            "citations": "",
            "url": "https://openreview.net/pdf/f8f615852fb80558006e8fe93e9819ce99b697b8.pdf",
            "summary": "Workshop version of the IDLM project, presenting inverse distillation for faster diffusion language model sampling.",
        },
        {
            "title": "Inverse-distilled Diffusion Language Models",
            "badge": "ICLR 2026 Workshop",
            "kind": "workshop",
            "authors": "David Li*, Nikita Gushchin*, Dmitry Abulkhanov, Eric Moulines, Ivan Oseledets, Maxim Panov, Alexander Korotin",
            "venue": "ICLR 2026 Workshop on Deep Generative Models in Machine Learning",
            "year": "2026",
            "citations": "",
            "url": "https://openreview.net/pdf?id=NrL7EDVFiD",
            "summary": "Workshop submission presenting the same inverse-distilled diffusion language model direction.",
        },
        {
            "title": "Inverse Bridge Matching Distillation",
            "badge": "ICML 2025",
            "kind": "conference",
            "authors": "Nikita Gushchin, David Li*, Daniil Selikhanovych*, Evgeny Burnaev, Dmitry Baranchuk, Alexander Korotin",
            "venue": "The 42nd International Conference on Machine Learning (ICML 2025)",
            "year": "2025",
            "citations": "7",
            "url": "https://openreview.net/pdf?id=UCJSF6Vt0C",
            "code_url": "https://github.com/ngushchin/IBMD",
            "summary": "Distills diffusion bridge models for conditional and unconditional image-to-image translation, accelerating generation by 4x to 100x in the reported setups.",
        },
        {
            "title": "Medical Semantic Segmentation with Diffusion Pretrain",
            "badge": "Preprint",
            "kind": "preprint",
            "authors": "David Li, Anvar Kurmukov, Mikhail Goncharov, Roman Sokolov, Mikhail Belyaev",
            "venue": "arXiv preprint arXiv:2501.19265",
            "year": "2025",
            "citations": "",
            "url": "https://arxiv.org/abs/2501.19265",
            "summary": "Uses anatomically guided diffusion pretraining to improve 3D medical semantic segmentation under limited labeled data.",
        },
    ],
    # Summary chips above the publication list. Edit by hand when the list changes.
    "publication_stats": [
        {"value": "5×", "label": "A*"},
        {"value": "2×", "label": "Oral"},
        {"value": "3×", "label": "Workshops"},
    ],
    # Blog posts, newest first. "url_name" is the route name in homepage/urls.py.
    "posts": [
        {
            "url_name": "idlm_blog",
            "kicker": "ICML 2026",
            "title": "Few-step text generation with Inverse Distillation",
            "description": "Inverse-distilled diffusion language models for fast parallel text generation.",
            "date": "May 29, 2026",
            "date_iso": "2026-05-29",
            "image": "homepage/blog/idlm-teaser.png",
            "image_width": 1956,
            "image_height": 796,
            "image_alt": "Teaser comparing diffusion training with inverse distillation",
        },
    ],
}
