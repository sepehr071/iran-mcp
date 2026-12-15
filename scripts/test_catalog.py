"""Regression checks for the published catalog. Run with python -m unittest discover -s scripts."""

import json
import re
import unittest

import catalog


class CatalogTests(unittest.TestCase):
    def test_account_and_local_tools(self):
        for key, example, count in [
            ("bale", "bot_get_new_messages", 10),
            ("divar", "dv_watch", 2),
            ("payping", "payping_send_invoice", 6),
            ("okala", "ok_login", 3),
        ]:
            with self.subTest(key=key):
                tools = catalog.tools(catalog.ROOT / "servers" / f"{key}-mcp" / "src")
                stateful = {t["name"] for t in tools if not t["read_only"]}
                self.assertIn(example, stateful)
                self.assertEqual(len(stateful), count)

    def test_skills_match_plugins(self):
        servers = json.loads((catalog.ROOT / "servers.json").read_bytes())
        config = json.loads((catalog.ROOT / ".mcp.json").read_bytes())["mcpServers"]
        for server in servers:
            key = server["name"].removesuffix("-mcp")
            plugin = catalog.ROOT / "plugins" / key
            with self.subTest(key=key):
                manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_bytes())
                skill = (plugin / "skills" / key / "SKILL.md").read_text(encoding="utf-8")
                self.assertEqual(manifest["mcpServers"], {key: config[key]})
                self.assertRegex(skill.splitlines()[2], r"[\u0600-\u06ff]")
                self.assertNotIn("Prices are Toman. Convert", skill)
                version = server["version"]
                if "pypi" in server:
                    self.assertIn("uvx " + config[key]["args"][0], skill)
                    version = config[key]["args"][0].rsplit("@", 1)[1]
                self.assertEqual(manifest["version"], catalog.plugin_version(version, skill))
                for tool in server["tools"]:
                    self.assertIn(f"`{tool['name']}`", skill)
                starters = next(line for line in skill.splitlines() if line.startswith("Suggested starting tools"))
                names = re.findall(r"`([\w.-]+)`", starters)
                self.assertTrue(names)
                self.assertLessEqual(set(names), {t["name"] for t in server["tools"] if t["read_only"]})

    def test_plugin_update_for_skill_only_change(self):
        version = catalog.plugin_version("1.2.3", "first")
        self.assertNotEqual(version, catalog.plugin_version("1.2.3", "second"))
        self.assertEqual(version, catalog.plugin_version("1.2.3", "first"))
        self.assertEqual(catalog.plugin_version("1.2.3", "a\nb"), catalog.plugin_version("1.2.3", "a\r\nb"))
