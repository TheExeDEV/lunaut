import json
import os
import pathlib
import tempfile
import unittest

from lsp_client import FIXTURES, LspClient, position_of, run_cli, to_key


class ConfigTests(unittest.TestCase):
	def test_config_luau_aliases(self):
		client = LspClient(FIXTURES / "config-luau")

		try:
			uri, diagnostics = client.open("main.luau")
			self.assertEqual(diagnostics, [])

			text = (FIXTURES / "config-luau" / "main.luau").read_text(encoding="utf-8")
			line, character = position_of(text, "limit", 1)
			hover = client.at("textDocument/hover", uri, line, character)
			self.assertIn("const limit: number", hover["contents"]["value"])
		finally:
			client.close()

	def test_base_luaurc_and_lua_files(self):
		client = LspClient(FIXTURES / "base-luaurc")

		try:
			_, diagnostics = client.open("main.luau")
			self.assertEqual(diagnostics, [])

			_, diagnostics = client.open("legacy.lua")
			self.assertEqual(diagnostics, [])
		finally:
			client.close()

	def test_require_path_completion(self):
		client = LspClient(FIXTURES / "basic")

		try:
			text = 'local a = require("@")\nlocal b = require("./lib/")\n'
			uri, _ = client.open("requires.luau", text)

			aliases = client.at("textDocument/completion", uri, 0, len('local a = require("@'))["items"]
			labels = {item["label"] for item in aliases}
			self.assertIn("@lib", labels)
			self.assertIn("./", labels)

			files = client.at("textDocument/completion", uri, 1, len('local b = require("./lib/'))["items"]
			edits = {item["textEdit"]["newText"] for item in files if "textEdit" in item}
			self.assertIn("./lib/math2", edits)
		finally:
			client.close()


class HomeAliasTests(unittest.TestCase):
	def setUp(self):
		self.tools = tempfile.TemporaryDirectory()
		self.base = pathlib.Path(self.tools.name).resolve()
		self.home = self.base / "home"
		self.project = self.base / "project"
		self.home.mkdir()
		self.project.mkdir()

		typedefs = self.home / ".lute" / "typedefs" / "1.0.0" / "std"
		typedefs.mkdir(parents=True)
		(typedefs / "fs.luau").write_text("return { exists = function(path: string): boolean return true end }\n", encoding="utf-8")
		(self.project / "main.luau").write_text('local fs = require("@std/fs")\nlocal found = fs.exists("x")\nprint(found)\n', encoding="utf-8")

		self.env = os.environ.copy()
		self.env["HOME"] = str(self.home)
		self.env["USERPROFILE"] = str(self.home)

	def tearDown(self):
		self.tools.cleanup()

	def configure(self, value):
		config = {"languageMode": "strict", "aliases": {"std": value}}
		(self.project / ".luaurc").write_text(json.dumps(config), encoding="utf-8")

	def analyze(self):
		return run_cli("analyze", "main.luau", cwd=self.project, env=self.env)

	def test_home_expansion(self):
		values = ("~/.lute/typedefs/1.0.0/std", "$HOME/.lute/typedefs/1.0.0/std", "${HOME}/.lute/typedefs/1.0.0/std")

		for value in values:
			with self.subTest(value=value):
				self.configure(value)
				result = self.analyze()
				self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
				self.assertIn("1 files, 0 errors, 0 warnings", result.stdout)

	@unittest.skipIf(os.name == "nt", "home symlink requires elevated privileges")
	def test_symlinked_home_resolves_to_real_path(self):
		real_home = self.base / "real-home"
		self.home.rename(real_home)
		home_link = self.base / "home-link"
		home_link.symlink_to(real_home, target_is_directory=True)
		self.env["HOME"] = str(home_link)
		self.env["USERPROFILE"] = str(home_link)
		self.configure("~/.lute/typedefs/1.0.0/std")

		module = real_home / ".lute" / "typedefs" / "1.0.0" / "std" / "fs.luau"
		client = LspClient(self.project, env=self.env)

		try:
			uri, diagnostics = client.open("main.luau")
			self.assertEqual(diagnostics, [])

			links = client.request("textDocument/documentLink", {"textDocument": {"uri": uri}})
			self.assertEqual(len(links), 1)
			self.assertEqual(to_key(links[0]["target"]), to_key(module.as_uri()))
		finally:
			client.close()


if __name__ == "__main__":
	unittest.main()
