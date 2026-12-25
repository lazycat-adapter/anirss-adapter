"""Contract tests for anirss-adapter (dev.libr.anirss)."""

from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class AdapterContractTest(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = ['package.yml', 'lzc-manifest.yml', 'lzc-build.yml', 'lazycat-action.yml', 'icon.png', 'content/backup/backup.sh']
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")

    def test_package_and_action_config(self) -> None:
        pkg = yaml.safe_load((ROOT / "package.yml").read_text(encoding="utf-8"))
        self.assertEqual(pkg.get("package"), 'dev.libr.anirss')
        self.assertTrue(pkg.get("version"))

        cfg = yaml.safe_load((ROOT / "lazycat-action.yml").read_text(encoding="utf-8"))
        self.assertEqual(cfg.get("version"), 2)
        self.assertEqual(cfg["build"]["compat_check"], "strict")
        self.assertEqual(cfg["images"][0]["service"], 'ani-rss')
        self.assertEqual(cfg["images"][0]["delivery"]["mode"], "lazycat")
        self.assertFalse(cfg["stores"]["official"]["create_if_missing"])

    def test_manifest_upgrade_compatibility(self) -> None:
        mf = yaml.safe_load((ROOT / "lzc-manifest.yml").read_text(encoding="utf-8"))
        app = mf.get("application", {})
        self.assertEqual(app.get("subdomain"), 'anirss')
        self.assertEqual(bool(app.get("multi_instance", False)), False)
        svc = mf.get("services", {}).get('ani-rss')
        self.assertIsNotNone(svc, "expected service ani-rss")
        self.assertEqual(svc.get("binds") or [], ['/lzcapp/var/config:/config', '/lzcapp/var/Media:/Media'])
        self.assertTrue(mf.get("ext_config", {}).get("enable_document_access") is True)


if __name__ == "__main__":
    unittest.main()
