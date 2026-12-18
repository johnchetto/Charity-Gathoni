import re

# The 9 main website pages (cv, certificate, return, 404 keep their own layouts)
FILES = [
    "index.html",
    "about.html",
    "philosophy.html",
    "projects.html",
    "services.html",
    "skills.html",
    "reference.html",
    "gallery.html",
    "contact.html",
]

ACTIVE_MAP = {
    "index.html": "index.html",
    "about.html": "about.html",
    "philosophy.html": "philosophy.html",
    "projects.html": "projects.html",
    "services.html": "services.html",
    "skills.html": "skills.html",
    "reference.html": "reference.html",
    "gallery.html": "gallery.html",
    "contact.html": "contact.html",
}

def build_nav(active_file):
    links = [
        ("index.html", "Home"),
        ("about.html", "About"),
        ("philosophy.html", "Philosophy"),
        ("projects.html", "Projects"),
        ("services.html", "Services"),
        ("skills.html", "Skills"),
        ("reference.html", "References"),
        ("gallery.html", "Gallery"),
        ("contact.html", "Contact"),
    ]
    out = ['    <nav id="nav-menu">']
    for href, label in links:
        cls = ' class="active"' if href == active_file else ''
        out.append(f'        <a href="{href}"{cls}>{label}</a>')
    out.append('    </nav>')
    return "\n".join(out)

FOOTER_HTML = """    <!-- FOOTER -->
    <footer>
        <div class="footer-grid">
            <div class="footer-brand">
                <h3>Charity Gathoni.</h3>
                <p>Dedicated Kiswahili & History educator committed to inspiring student growth, cultural awareness, and academic excellence.</p>
                <div class="footer-socials">
                    <a href="tel:0706420899" title="Call"><i class="fas fa-phone"></i></a>
                    <a href="mailto:gathonicharity604@gmail.com" title="Email"><i class="fas fa-envelope"></i></a>
                    <a href="https://wa.me/254706420899" target="_blank" rel="noopener noreferrer" title="WhatsApp"><i class="fab fa-whatsapp"></i></a>
                </div>
            </div>

            <div class="footer-col">
                <h4>Quick Links</h4>
                <ul class="footer-links">
                    <li><a href="index.html">Home</a></li>
                    <li><a href="about.html">About</a></li>
                    <li><a href="philosophy.html">Teaching Philosophy</a></li>
                    <li><a href="projects.html">Projects</a></li>
                    <li><a href="services.html">Services</a></li>
                </ul>
            </div>

            <div class="footer-col">
                <h4>Explore</h4>
                <ul class="footer-links">
                    <li><a href="skills.html">Skills</a></li>
                    <li><a href="reference.html">References</a></li>
                    <li><a href="gallery.html">Gallery</a></li>
                    <li><a href="cv.html">View CV</a></li>
                    <li><a href="certificate.html">Certificate</a></li>
                </ul>
            </div>
        </div>

        <div class="footer-bottom">
            <p>&copy; 2026 Charity Gathoni Kabugi. All Rights Reserved.</p>
        </div>
    </footer>"""

# Tighter nav spacing so 9 links fit comfortably on desktop
NAV_CSS_PATCH = """
        /* Adjust nav for 9 links */
        nav { display: flex; gap: 18px; flex-wrap: wrap; justify-content: flex-end; align-items: center; }
        nav a { font-size: 0.82rem; white-space: nowrap; }
"""

for filename in FILES:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"[SKIP] Not found: {filename}")
        continue

    # 1. Replace <nav id="nav-menu">...</nav>
    new_nav = build_nav(ACTIVE_MAP[filename])
    content, nav_count = re.subn(
        r'<nav id="nav-menu">.*?</nav>',
        new_nav,
        content,
        flags=re.DOTALL
    )

    # 2. Replace <footer>...</footer> if present
    content, foot_count = re.subn(
        r'<!-- FOOTER -->\s*<footer>.*?</footer>',
        FOOTER_HTML,
        content,
        flags=re.DOTALL
    )

    # 3. Inject nav spacing tweak before </style> if not already added
    if "/* Adjust nav for 9 links */" not in content and "</style>" in content:
        content = content.replace("</style>", NAV_CSS_PATCH + "\n    </style>", 1)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[OK] {filename} | nav updated: {nav_count} | footer updated: {foot_count}")