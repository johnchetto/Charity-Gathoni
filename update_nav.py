import os
import re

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

NAV_LINKS = [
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
                    <li><a href="philosophy.html">Philosophy</a></li>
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

NAV_CSS = """
        /* === 9-LINK NAV FIT === */
        nav { display: flex; gap: 16px; flex-wrap: wrap; justify-content: flex-end; align-items: center; }
        nav a { font-size: 0.82rem; white-space: nowrap; }
"""

def build_nav(active_file):
    lines = ['    <nav id="nav-menu">']
    for href, label in NAV_LINKS:
        active = ' class="active"' if href == active_file else ''
        lines.append(f'        <a href="{href}"{active}>{label}</a>')
    lines.append('    </nav>')
    return "\n".join(lines)

for filename in FILES:
    if not os.path.exists(filename):
        print(f"[MISSING] {filename}")
        continue

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # Replace nav block
    content, nav_count = re.subn(
        r'<nav[^>]*id=["\']nav-menu["\'][^>]*>.*?</nav>',
        build_nav(filename),
        content,
        flags=re.DOTALL | re.IGNORECASE
    )

    # Update footer if present
    content, foot_count = re.subn(
        r'<!--\s*FOOTER\s*-->.*?<footer>.*?</footer>',
        FOOTER_HTML,
        content,
        flags=re.DOTALL | re.IGNORECASE
    )

    # Add 9-link CSS before </style>
    if "9-LINK NAV FIT" not in content and "</style>" in content:
        content = content.replace("</style>", NAV_CSS + "\n    </style>", 1)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[OK] {filename} | nav replaced: {nav_count} | footer replaced: {foot_count}")