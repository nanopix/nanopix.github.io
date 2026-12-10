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
        self._current_link = False
        self._preview_notice = False

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "meta" and attrs.get("name") == "robots":
            self.robots = attrs.get("content")
        if "preview-notice" in attrs.get("class", "").split():
            self._preview_notice = True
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

    def handle_data(self, data):
        if self._current_link and data.strip():
            self.current_links.append(data.strip())
        if self._preview_notice:
            self.preview_notice += data


class PreviewBuildTests(unittest.TestCase):
    def test_release_builds_keep_links_assets_and_current_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            preview = Path(tmp) / "preview"
            shutil.copytree(
                ROOT / "preview",
                preview,
                ignore=shutil.ignore_patterns("_site", ".engobe"),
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
                    }
                    pages = {}
                    for relative in expected:
                        parser = PageParser()
                        parser.feed((output / relative).read_text(encoding="utf-8"))
                        pages[relative] = parser
                        self.assertEqual(parser.current_links, [expected[relative]])
                        self.assertEqual(parser.robots, "noindex, nofollow")
                        self.assertIn("Entwicklungsvorschau", parser.preview_notice)
                        self.assertIn("nicht freigegeben", parser.preview_notice)
                        self.assertIn("kunden", parser.ids)
                        self.assertIn("#kunden", parser.references)
                        for customer_url in (
                            "https://support.nanopix.de/",
                            "https://mail.nanopix.de",
                            "https://status.nanopix.de/status/core",
                        ):
                            self.assertIn(customer_url, parser.references, relative)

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
