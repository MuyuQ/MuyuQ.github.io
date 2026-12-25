"""离线回归：只写临时目录，不访问真实站点，也不改仓库 site/。"""

import gzip
import json
import tempfile
import unittest
from pathlib import Path

from main import stage_sources
from scripts.check_site import validate


CONFIG = """[project]
site_url = "https://example.test/"
[project.theme]
custom_dir = "overrides"
"""


class SiteTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.site = self.root / "site"
        self.docs = self.root / "docs"
        self.docs.mkdir()
        (self.root / "overrides").mkdir()
        (self.root / "zensical.toml").write_text(CONFIG, "utf-8")
        (self.docs / "index.md").write_text("# 首页", "utf-8")
        (self.docs / "中 文.md").write_text("# 正文", "utf-8")
        (self.site / "中 文").mkdir(parents=True)
        (self.site / "404.html").write_text("<h1>未找到</h1>", "utf-8")
        self.home = self.site / "index.html"
        self.home.write_text(
            '<link rel="canonical" href="https://example.test/"><h1>首页</h1>'
            '<a href="%E4%B8%AD%20%E6%96%87/#%E8%AF%8D">词</a>',
            "utf-8",
        )
        self.article = self.site / "中 文/index.html"
        self.article.write_text(
            '<link rel="canonical" href="https://example.test/中%20文/">'
            '<h1>正文</h1><h2 id="词">一节</h2><a href="../">首页</a>',
            "utf-8",
        )
        self.xml = (
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            "<url><loc>https://example.test/</loc></url>"
            "<url><loc>https://example.test/中%20文/</loc></url></urlset>"
        ).encode()
        (self.site / "sitemap.xml").write_bytes(self.xml)
        self.items = [
            {"title": "首页", "location": ""},
            {"title": "正文", "location": "中%20文/"},
            {"title": "一节", "location": "中%20文/#词"},
        ]
        self.write_search(self.items)

    def write_search(self, items):
        (self.site / "search.json").write_text(json.dumps({"items": items}), "utf-8")

    def test_unicode_spaces_and_fragments(self):
        self.assertIn("3 条搜索结果", validate(self.root))

    def test_stage_omits_previous_build_and_hidden_notes(self):
        drafts = self.docs / ".writing"
        drafts.mkdir()
        (drafts / "draft.md").write_text("draft", "utf-8")
        work = self.root / "stage"
        work.mkdir()
        original = self.home.read_bytes()
        stage_sources(self.root, work)
        self.assertFalse((work / "site").exists())
        self.assertFalse((work / "docs/.writing").exists())
        self.assertTrue((work / "docs/中 文.md").is_file())
        self.assertEqual(self.home.read_bytes(), original)

    def test_stage_refuses_a_different_output_location(self):
        config = CONFIG.replace("[project]", '[project]\nsite_dir = "../other"')
        (self.root / "zensical.toml").write_text(config, "utf-8")
        with self.assertRaisesRegex(ValueError, "隔离目录"):
            stage_sources(self.root, self.root / "stage")

    def test_markdown_route_collision(self):
        (self.docs / "中 文").mkdir()
        (self.docs / "中 文/index.md").touch()
        with self.assertRaisesRegex(ValueError, "页面路径冲突"):
            validate(self.root)

    def test_hidden_output_and_stale_html(self):
        (self.site / ".private").touch()
        (self.site / "old.html").write_text("<h1>已删除</h1>", "utf-8")
        with self.assertRaises(ValueError) as caught:
            validate(self.root)
        self.assertIn("隐藏文件", str(caught.exception))
        self.assertIn("多余页面：old.html", str(caught.exception))

    def test_duplicate_ids_and_bad_anchor(self):
        with self.article.open("a", encoding="utf-8") as stream:
            stream.write('<i id="词"></i><a href="#missing">旧锚点</a>')
        with self.assertRaises(ValueError) as caught:
            validate(self.root)
        self.assertIn("重复的页面 ID", str(caught.exception))
        self.assertIn("锚点不存在", str(caught.exception))

    def test_main_search_result_cannot_be_replaced_by_a_section(self):
        self.write_search([self.items[0], self.items[2]])
        with self.assertRaisesRegex(ValueError, "搜索索引缺少：中 文"):
            validate(self.root)

    def test_search_rejects_non_article_destinations_and_duplicate_records(self):
        for location, reason in [
            ("404.html", "不是已发布的文章"),
            ("search.json", "不是已发布的文章"),
            ("https://other.test/", "指向站外"),
            ("中 文/#missing", "锚点不存在"),
            ("中 文/#%E8%AF%8D", "重复的搜索地址"),
        ]:
            with self.subTest(location=location):
                self.write_search([*self.items, {"title": "另一项", "location": location}])
                with self.assertRaisesRegex(ValueError, reason):
                    validate(self.root)

    def test_missing_or_malformed_indexes_explain_which_file_failed(self):
        for name in ("sitemap.xml", "search.json"):
            path = self.site / name
            original = path.read_bytes()
            path.unlink()
            with self.assertRaisesRegex(ValueError, name):
                validate(self.root)
            path.write_bytes(b"not an index")
            with self.assertRaisesRegex(ValueError, name):
                validate(self.root)
            path.write_bytes(original)
        for items in (None, [{}], [{"location": ""}]):
            self.write_search(items)
            with self.assertRaisesRegex(ValueError, "search.json"):
                validate(self.root)

    def test_optional_compressed_sitemap_must_match(self):
        compressed = self.site / "sitemap.xml.gz"
        compressed.write_bytes(gzip.compress(self.xml))
        validate(self.root)
        for blob in (gzip.compress(b"<urlset/>"), b"not a gzip file"):
            compressed.write_bytes(blob)
            with self.assertRaisesRegex(ValueError, "sitemap.xml.gz"):
                validate(self.root)

    def test_missing_html_is_not_excused_by_an_incomplete_sitemap(self):
        self.article.unlink()
        (self.site / "sitemap.xml").write_text(
            "<urlset><url><loc>https://example.test/</loc></url></urlset>", "utf-8"
        )
        with self.assertRaises(ValueError) as caught:
            validate(self.root)
        self.assertIn("缺少页面", str(caught.exception))
        self.assertIn("sitemap.xml 与文章清单不一致", str(caught.exception))
