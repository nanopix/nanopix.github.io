import base64
import re
import shutil
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.references = []
        self.images = []
        self.current_links = []
        self.robots = None
        self.preview_notice = ""
        self.price_terms = []
        self.price_amounts = []
        self.footer_links = []
        self.footer_titles = []
        self.footer_address = ""
        self.footer_contact_icons = []
        self.feature_sequences = {}
        self.main_links = []
        self.email_links = []
        self.email_scripts = []
        self.no_script_text = {"main": "", "footer": ""}
        self._no_script = False
        self._current_link = False
        self._preview_notice = False
        self._price_section = False
        self._price_field = None
        self._footer = False
        self._footer_address = False
        self._footer_title = False
        self._feature_section = None
        self._main = False

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "meta" and attrs.get("name") == "robots":
            self.robots = attrs.get("content")
        if "preview-notice" in attrs.get("class", "").split():
            self._preview_notice = True
        if tag == "section" and attrs.get("id") == "preise":
            self._price_section = True
        if tag == "footer":
            self._footer = True
        if self._footer and tag == "address":
            self._footer_address = True
        if self._footer_address and tag == "svg":
            self.footer_contact_icons.append(attrs)
        if tag == "main":
            self._main = True
        if tag == "noscript":
            self._no_script = True
        if tag == "a" and "obfuscated-email" in attrs.get("class", "").split():
            self.email_links.append((attrs, "footer" if self._footer else "main" if self._main else None))
        if tag == "script" and "email-protect" in attrs.get("src", ""):
            self.email_scripts.append(attrs)
        if self._main and tag == "a" and attrs.get("href"):
            self.main_links.append(attrs["href"])
        if self._footer and tag == "h2" and "footer-title" in attrs.get("class", "").split():
            self._footer_title = True
        if self._footer and tag == "a" and attrs.get("href"):
            self.footer_links.append(attrs["href"])
        if tag == "section" and attrs.get("id") in {"unternehmen", "administration", "hosting", "vereine"}:
            self._feature_section = attrs["id"]
            self.feature_sequences[self._feature_section] = []
        if self._feature_section:
            if tag == "div" and "feature-copy" in attrs.get("class", "").split():
                self.feature_sequences[self._feature_section].append("text")
            if tag == "img":
                self.feature_sequences[self._feature_section].append("image")
        if self._price_section and tag in {"dt", "dd"}:
            self._price_field = tag
        if tag in {"a", "link"} and attrs.get("href"):
            self.references.append(attrs["href"])
        if tag in {"img", "script"} and attrs.get("src"):
            self.references.append(attrs["src"])
        if tag == "img":
            self.images.append(attrs)
        if tag == "a" and attrs.get("aria-current") == "page":
            self._current_link = True

    def handle_endtag(self, tag):
        if tag == "a":
            self._current_link = False
        if tag == "div" and self._preview_notice:
            self._preview_notice = False
        if tag in {"dt", "dd"}:
            self._price_field = None
        if tag == "section" and self._price_section:
            self._price_section = False
        if tag == "section" and self._feature_section:
            self._feature_section = None
        if tag == "h2":
            self._footer_title = False
        if tag == "footer":
            self._footer = False
        if tag == "address":
            self._footer_address = False
        if tag == "main":
            self._main = False
        if tag == "noscript":
            self._no_script = False

    def handle_data(self, data):
        if self._current_link and data.strip():
            self.current_links.append(data.strip())
        if self._preview_notice:
            self.preview_notice += data
        if self._price_field == "dt":
            self.price_terms.append(data.strip())
        if self._price_field == "dd":
            self.price_amounts.append(data.strip())
        if self._footer_title:
            self.footer_titles.append(data.strip())
        if self._footer_address:
            self.footer_address += data
        if self._no_script and (self._main or self._footer):
            self.no_script_text["footer" if self._footer else "main"] += data


class PreviewBuildTests(unittest.TestCase):
    def test_release_builds_keep_links_assets_and_current_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            preview = Path(tmp) / "preview"
            shutil.copytree(
                ROOT / "preview",
                preview,
                ignore=shutil.ignore_patterns("_site", "image-cache"),
            )
            for content in [
                "content/index.md",
                "content/pages/kontakt.md",
                "content/pages/impressum.md",
                "content/pages/datenschutz.md",
            ]:
                path = preview / content
                changed, count = re.subn(
                    r"(?m)^title: .+$", "title: Alternativer Seitentitel",
                    path.read_text(encoding="utf-8"),
                )
                self.assertEqual(count, 1)
                path.write_text(changed, encoding="utf-8")

            for base_path in ("/", "/unterpfad/"):
                with self.subTest(base_path=base_path):
                    base_url = f"https://example.test{base_path}"
                    subprocess.run(
                        ["dotnet", "tool", "run", "engobe", "--", "build", str(preview), "--release", "--base-url", base_url],
                        cwd=ROOT,
                        check=True,
                    )
                    output = preview / "_site"
                    expected = {
                        "index.html": "Start",
                        "kontakt/index.html": "Kontakt",
                        "impressum/index.html": "Impressum",
                        "datenschutz/index.html": "Datenschutz",
                        "ueber-uns/index.html": "Über uns",
                    }
                    pages = {}
                    for relative in expected:
                        parser = PageParser()
                        html = (output / relative).read_text(encoding="utf-8")
                        parser.feed(html)
                        pages[relative] = parser
                        expected_current_links = [expected[relative]]
                        if relative == "ueber-uns/index.html":
                            expected_current_links.append(expected[relative])
                        self.assertEqual(parser.current_links, expected_current_links)
                        self.assertEqual(parser.robots, "noindex, nofollow")
                        self.assertIn("Entwicklungsvorschau", parser.preview_notice)
                        self.assertIn("nicht freigegeben", parser.preview_notice)
                        self.assertIn("kunden", parser.ids)
                        self.assertIn("#kunden", parser.references)
                        self.assertEqual(parser.footer_titles, ["Kontakt", "Quicklinks", "Für Kunden"])
                        self.assertIn("Blumenstraße 8", parser.footer_address)
                        self.assertIn("75228 Ispringen", parser.footer_address)
                        self.assertEqual(len(parser.footer_contact_icons), 2)
                        self.assertTrue(all(icon.get("aria-hidden") == "true" for icon in parser.footer_contact_icons))
                        self.assertNotIn("hallo@nanopix.de", html)
                        self.assertNotIn("mailto:hallo@nanopix.de", html)
                        self.assertRegex(html, r"\.obfuscated-email\s*\{\s*display:\s*none;?\s*\}")
                        self.assertEqual(len(parser.email_scripts), 1)
                        script = parser.email_scripts[0]
                        self.assertIn("defer", script)
                        self.assertRegex(script["src"], r"/plugins/email-protect/email-protect(?:\.[0-9a-f]{8})?\.js$")
                        has_main_email = relative in {"kontakt/index.html", "impressum/index.html"}
                        locations = ["main", "footer"] if has_main_email else ["footer"]
                        self.assertEqual([location for _, location in parser.email_links], locations)
                        for link, _ in parser.email_links:
                            self.assertEqual(link["href"], "#")
                            self.assertEqual(base64.b64decode(link["data-e"]).decode(), "hallo@nanopix.de")
                        self.assertIn("hallo [at] nanopix.de", parser.no_script_text["footer"])
                        if has_main_email:
                            self.assertIn("hallo [at] nanopix.de", parser.no_script_text["main"])
                        self.assertIn("https://creativecommons.org/licenses/by/4.0/", parser.footer_links)
                        if relative == "impressum/index.html":
                            self.assertIn("Entwurf – noch nicht rechtlich geprüft", html)
                            self.assertIn("Pascal André Soell und Marcel Kummerow GbR", html)
                            self.assertNotIn("41320/59004", html)
                        if relative == "ueber-uns/index.html":
                            self.assertIn("Seit 2014", html)
                            self.assertIn("Gemeinnützige NGOs und Vereine", html)
                            self.assertIn("IT mit Herzblut. Ohne Allüren.", html)
                            self.assertIn("aria-roledescription=Karussell", html)
                            self.assertEqual(html.count("data-carousel-slide"), 2)
                            self.assertIn('aria-label="1 von 2: Marcel Kummerow"', html)
                            self.assertIn('aria-label="2 von 2: Pascal André Soell"', html)
                            self.assertRegex(html, r"/assets/js/about-carousel(?:\.[0-9a-f]{8})?\.js")
                            self.assertRegex(html, r"/assets/img/about-marcel(?:\.[0-9a-f]{8})?\.jpg")
                            self.assertRegex(html, r"/assets/img/about-pascal(?:\.[0-9a-f]{8})?\.jpg")
                            self.assertIn('data-carousel-controls="" hidden=""', html)
                            self.assertIn('data-carousel-markers="" aria-label="Porträt auswählen" hidden=""', html)
                        for customer_url in (
                            "https://support.nanopix.de/",
                            "https://mail.nanopix.de",
                            "https://status.nanopix.de/status/core",
                        ):
                            self.assertIn(customer_url, parser.footer_links, relative)

                    for name in (
                        "vereinsgemeinschaft", "beratung-zusammenarbeit",
                        "administration-network", "hosting-pakete",
                    ):
                        images = [
                            image for image in pages["index.html"].images
                            if re.search(rf"/img/{name}(?:\.[0-9a-f]{{8}})?\.svg$", image.get("src", ""))
                        ]
                        self.assertEqual(len(images), 1, name)
                        self.assertEqual(images[0].get("alt"), "", name)

                    home = pages["index.html"]
                    self.assertIn("preise", home.ids)
                    self.assertEqual(home.feature_sequences, {
                        "unternehmen": ["text", "image"],
                        "administration": ["text", "image"],
                        "hosting": ["text", "image"],
                        "vereine": ["text", "image"],
                    })
                    self.assertEqual(len(home.price_terms), len(home.price_amounts))
                    self.assertEqual(list(zip(home.price_terms, home.price_amounts)), [
                        ("Einmaliges Aufsetzen der Cloud-Infrastruktur", "30 € / einmalig"),
                        ("Webhosting (small)", "15,00 € / Monat"),
                        (".de-Domäne", "5,00 € / Jahr"),
                        ("Primärer/Sekundärer DNS", "1,00 € / Jahr"),
                        ("TLS/SSL-Zertifikat (Managed)", "5,00 € / Jahr"),
                        ("TLS/SSL-Zertifikat (Standard)", "65,00 € / Jahr"),
                        ("TLS/SSL-Zertifikat (Wildcard)", "260,00 € / Jahr"),
                        ("Umzug einer Webseite", "20,00 € / Stunde"),
                        ("Technischer Support", "120,00 € / Stunde"),
                    ])

                    contact = pages["kontakt/index.html"]
                    contact_html = (output / "kontakt/index.html").read_text(encoding="utf-8")
                    self.assertNotIn("Platzhalter · nicht freigegeben", contact_html)
                    self.assertIn("Kontaktformular ist geplant", contact_html)
                    for relative in ("impressum/index.html", "datenschutz/index.html"):
                        self.assertIn(
                            "Platzhalter · nicht freigegeben",
                            (output / relative).read_text(encoding="utf-8"),
                        )

                    for relative, page in pages.items():
                        page_url = urljoin(base_url, relative)
                        for reference in page.references:
                            url = urlsplit(urljoin(page_url, reference))
                            if url.scheme not in {"http", "https"} or url.netloc != "example.test":
                                continue
                            self.assertTrue(url.path.startswith(base_path), f"{relative}: {reference}")
                            target = unquote(url.path[len(base_path):]) or "index.html"
                            if target.endswith("/"):
                                target += "index.html"
                            self.assertTrue((output / target).is_file(), f"{relative}: {reference}")
                            if url.fragment:
                                self.assertIn(unquote(url.fragment), pages[target].ids, f"{relative}: {reference}")


if __name__ == "__main__":
    unittest.main()
