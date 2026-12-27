from datetime import datetime, timezone
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch
import urllib.error

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import generate_kata as gk


def make_http_response(content: str) -> MagicMock:
    payload = json.dumps({"choices": [{"message": {"content": content}}]}).encode("utf-8")
    resp = MagicMock()
    resp.read.return_value = payload
    resp.__enter__.return_value = resp
    resp.__exit__.return_value = False
    return resp


def make_http_error(code: int, message: str = "err") -> urllib.error.HTTPError:
    return urllib.error.HTTPError(
        url=gk.API_URL,
        code=code,
        msg=message,
        hdrs={},
        fp=io.BytesIO(message.encode("utf-8")),
    )


SAMPLE_KATA_JSON = json.dumps(
    {
        "solution_code": "def add(a: int, b: int) -> int:\n    return a + b\n",
        "test_code": (
            "import sys\nfrom pathlib import Path\n"
            "sys.path.insert(0, str(Path(__file__).resolve().parent))\n"
            "from solution import add\n\n"
            "def test_add():\n    assert add(2, 3) == 5\n"
        ),
        "kata_readme": "# Sample Kata\n\nZaman karmasikligi: O(1)\n",
    }
)


class TestDailyAlgoForge(unittest.TestCase):
    def setUp(self) -> None:
        self._orig_cwd = os.getcwd()
        self.tmp = tempfile.TemporaryDirectory()
        self.tmp_path = Path(self.tmp.name)
        os.chdir(self.tmp_path)

        (self.tmp_path / "README.md").write_text(
            "# Daily Algo Forge\n\n<!-- KATA_LIST -->\n*İlk otomatik kata bekleniyor...*\n",
            encoding="utf-8",
        )
        (self.tmp_path / "topics.json").write_text(
            json.dumps(
                [
                    {
                        "id": "001_lru_cache",
                        "title": "LRU Cache",
                        "category": "Data Structures",
                        "difficulty": "Medium",
                        "description": "O(1) LRU Cache.",
                        "status": "pending",
                    },
                    {
                        "id": "002_trie",
                        "title": "Trie Engine",
                        "category": "Data Structures",
                        "difficulty": "Medium",
                        "description": "Prefix autocomplete.",
                        "status": "pending",
                    },
                ],
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        os.chdir(self._orig_cwd)
        self.tmp.cleanup()

    def test_daily_target_varies_naturally_between_8_and_12(self) -> None:
        targets = [gk.get_daily_target(f"2026-12-{day:02d}", 8, 12) for day in range(1, 31)]
        self.assertTrue(all(8 <= t <= 12 for t in targets))
        self.assertGreaterEqual(len(set(targets)), 4, "Hedefler gunlere gore yeterince degisken degil")

    def test_slot_pacing_always_hits_exact_daily_target(self) -> None:
        """16 saatlik pencere (05..20 UTC) sonunda her gun tam olarak daily_target'a ulasilmali."""
        for day in range(1, 15):
            date_str = f"2026-12-{day:02d}"
            target = gk.get_daily_target(date_str, 8, 12)
            done = 0
            for hour in range(5, 21):
                if gk.should_run_in_slot(date_str, hour, done, target, window_end_hour=20):
                    done += 1
            self.assertEqual(done, target, f"{date_str} icin hedef {target}, yapilan {done}")

    def test_extract_json_with_markdown_fences_and_prose(self) -> None:
        raw = 'Iste yanitin:\n```json\n{"a": "1", "b": "2"}\n```\nBasarilar!'
        self.assertEqual(gk.extract_json_object(raw), {"a": "1", "b": "2"})

    def test_extract_json_preserves_nested_markdown_code_blocks(self) -> None:
        nested = {
            "solution_code": "d = {'k': 1}\n",
            "test_code": "assert True\n",
            "kata_readme": '# Ornek\n\n```python\ndata = {"a": 1}\n```\n',
        }
        self.assertEqual(gk.extract_json_object(json.dumps(nested)), nested)
        wrapped = f"```json\n{json.dumps(nested)}\n```"
        self.assertEqual(gk.extract_json_object(wrapped), nested)

    def test_extract_json_rejects_empty_and_non_dict(self) -> None:
        with self.assertRaises(ValueError):
            gk.extract_json_object("   ")
        with self.assertRaises(ValueError):
            gk.extract_json_object("[1, 2, 3]")

    def test_call_gemini_retries_on_503_and_429(self) -> None:
        with (
            patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}),
            patch("urllib.request.urlopen") as mock_open,
            patch("time.sleep") as mock_sleep,
        ):
            mock_open.side_effect = [
                make_http_error(503, "UNAVAILABLE"),
                make_http_error(429, "RATE_LIMIT"),
                make_http_response('{"ok": true}'),
            ]
            result = gk.call_gemini_json([{"role": "user", "content": "hi"}])
            self.assertEqual(result, {"ok": True})
            self.assertEqual(mock_open.call_count, 3)
            self.assertEqual([c.args[0] for c in mock_sleep.call_args_list], [5, 10])

    def test_call_gemini_falls_back_to_secondary_model_on_429_and_404(self) -> None:
        with (
            patch.dict(
                os.environ,
                {
                    "GEMINI_API_KEY": "test-key",
                    "LLM_MODELS": "gemini-2.5-flash-lite,gemini-2.5-flash",
                },
            ),
            patch("urllib.request.urlopen") as mock_open,
            patch("time.sleep"),
        ):
            # Birincil model 3 kez 429 verince yedek modele gecmeli ve basarili olmali
            mock_open.side_effect = [
                make_http_error(429, "RATE_LIMIT"),
                make_http_error(429, "RATE_LIMIT"),
                make_http_error(429, "RATE_LIMIT"),
                make_http_response('{"fallback": true}'),
            ]
            result = gk.call_gemini_json([{"role": "user", "content": "hi"}])
            self.assertEqual(result, {"fallback": True})
            self.assertEqual(mock_open.call_count, 4)
            # 4. cagri yedek model ile yapilmis olmali
            last_req = mock_open.call_args_list[-1].args[0]
            self.assertEqual(json.loads(last_req.data.decode("utf-8"))["model"], "gemini-2.5-flash")

        with (
            patch.dict(
                os.environ,
                {
                    "GEMINI_API_KEY": "test-key",
                    "LLM_MODELS": "missing-model,gemini-2.5-flash",
                },
            ),
            patch("urllib.request.urlopen") as mock_open,
            patch("time.sleep"),
        ):
            # Birincil model 404 verince beklemeksizin yedek modele gecmeli
            mock_open.side_effect = [
                make_http_error(404, "NOT_FOUND"),
                make_http_response('{"ok": true}'),
            ]
            result = gk.call_gemini_json([{"role": "user", "content": "hi"}])
            self.assertEqual(result, {"ok": True})
            self.assertEqual(mock_open.call_count, 2)

    def test_persistent_429_exits_cleanly_without_crashing(self) -> None:
        gh_out = self.tmp_path / "github_output.txt"
        with (
            patch.dict(
                os.environ,
                {
                    "GEMINI_API_KEY": "test-key",
                    "GITHUB_OUTPUT": str(gh_out),
                    "FORCE_RUN": "true",
                    "JITTER_MAX_SECONDS": "0",
                },
            ),
            patch("urllib.request.urlopen", side_effect=make_http_error(429, "RESOURCE_EXHAUSTED")),
            patch("time.sleep"),
        ):
            gk.main(now_utc=datetime(2026, 12, 27, 10, 0, tzinfo=timezone.utc))

        self.assertIn("has_new_kata=false", gh_out.read_text(encoding="utf-8"))
        self.assertFalse((self.tmp_path / "katas" / "001_lru_cache").exists())

    def test_call_gemini_fails_fast_on_401(self) -> None:
        with (
            patch.dict(os.environ, {"GEMINI_API_KEY": "bad-key"}),
            patch("urllib.request.urlopen", side_effect=make_http_error(401, "Unauthorized")) as mock_open,
            patch("time.sleep") as mock_sleep,
        ):
            with self.assertRaises(RuntimeError) as ctx:
                gk.call_gemini_json([{"role": "user", "content": "hi"}])
            self.assertIn("401", str(ctx.exception))
            self.assertEqual(mock_open.call_count, 1)
            mock_sleep.assert_not_called()

    def test_invent_new_topic_retries_on_duplicate_title(self) -> None:
        existing = [
            {"id": "001_lru_cache", "title": "LRU Cache", "status": "completed"},
        ]
        dup_topic = json.dumps(
            {
                "slug": "lru_cache",
                "title": "lru cache",
                "category": "Data Structures",
                "difficulty": "Medium",
                "description": "Tekrar eden konu.",
            }
        )
        fresh_topic = json.dumps(
            {
                "slug": "lru_cache",
                "title": "Consistent Hash Ring",
                "category": "Distributed Systems",
                "difficulty": "Hard",
                "description": "Dengeli dagitim.",
            }
        )
        with (
            patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}),
            patch("urllib.request.urlopen") as mock_open,
        ):
            mock_open.side_effect = [
                make_http_response(dup_topic),
                make_http_response(fresh_topic),
            ]
            item = gk.invent_new_topic(existing)
            self.assertEqual(item["title"], "Consistent Hash Ring")
            self.assertEqual(item["id"], "002_lru_cache")
            self.assertEqual(mock_open.call_count, 2)

    def test_run_pytest_handles_timeout(self) -> None:
        with patch("subprocess.run", side_effect=subprocess.TimeoutExpired(cmd="pytest", timeout=1)):
            passed, out = gk.run_pytest(Path("dummy.py"), timeout=1)
            self.assertFalse(passed)
            self.assertIn("zaman asimina ugradi", out)

    def test_full_day_three_runs_including_auto_invented_topic(self) -> None:
        gh_out = self.tmp_path / "github_output.txt"
        invented_topic = json.dumps(
            {
                "slug": "skip_list",
                "title": "Skip List",
                "category": "Data Structures",
                "difficulty": "Hard",
                "description": "O(log n) olasiliksal arama yapisi.",
            }
        )

        with (
            patch.dict(
                os.environ,
                {
                    "GEMINI_API_KEY": "test-key",
                    "GITHUB_OUTPUT": str(gh_out),
                    "FORCE_RUN": "true",
                    "JITTER_MAX_SECONDS": "0",
                },
            ),
            patch("urllib.request.urlopen") as mock_open,
            patch.object(gk, "run_pytest", return_value=(True, "1 passed")),
        ):
            mock_open.side_effect = [
                make_http_response(SAMPLE_KATA_JSON),
                make_http_response(SAMPLE_KATA_JSON),
                make_http_response(invented_topic),
                make_http_response(SAMPLE_KATA_JSON),
            ]

            now = datetime(2026, 12, 27, 10, 0, tzinfo=timezone.utc)
            gk.main(now_utc=now)
            gk.main(now_utc=now)
            gk.main(now_utc=now)

        topics = json.loads((self.tmp_path / "topics.json").read_text(encoding="utf-8"))
        self.assertEqual(len(topics), 3)
        self.assertTrue(all(t["status"] == "completed" and t["completed_at"] == "2026-12-27" for t in topics))
        self.assertEqual(topics[2]["id"], "003_skip_list")

        for tid in ("001_lru_cache", "002_trie", "003_skip_list"):
            self.assertTrue((self.tmp_path / "katas" / tid / "solution.py").exists())
            self.assertTrue((self.tmp_path / "katas" / tid / "test_solution.py").exists())
            self.assertTrue((self.tmp_path / "katas" / tid / "README.md").exists())

        readme = (self.tmp_path / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("İlk otomatik kata bekleniyor", readme)
        self.assertIn("LRU Cache", readme)
        self.assertIn("Trie Engine", readme)
        self.assertIn("Skip List", readme)
        self.assertNotIn("<!-- KATA_LIST -->\n\n", readme)

        out_text = gh_out.read_text(encoding="utf-8")
        self.assertIn("has_new_kata=true", out_text)
        self.assertIn("kata_id=003_skip_list", out_text)

    def test_skips_when_daily_target_already_reached(self) -> None:
        gh_out = self.tmp_path / "github_output.txt"
        today = "2026-12-27"
        target = gk.get_daily_target(today, 8, 12)
        completed_topics = [
            {
                "id": f"{i:03d}_t",
                "title": f"Topic {i}",
                "category": "Algo",
                "difficulty": "Easy",
                "description": "desc",
                "status": "completed",
                "completed_at": today,
            }
            for i in range(1, target + 1)
        ]
        (self.tmp_path / "topics.json").write_text(json.dumps(completed_topics), encoding="utf-8")

        with (
            patch.dict(os.environ, {"GITHUB_OUTPUT": str(gh_out), "FORCE_RUN": "false", "JITTER_MAX_SECONDS": "0"}),
            patch("urllib.request.urlopen") as mock_open,
        ):
            gk.main(now_utc=datetime(2026, 12, 27, 15, 0, tzinfo=timezone.utc))
            mock_open.assert_not_called()

        self.assertIn("has_new_kata=false", gh_out.read_text(encoding="utf-8"))

    def test_self_healing_recovers_from_pytest_and_json_errors(self) -> None:
        with (
            patch.dict(os.environ, {"GEMINI_API_KEY": "test-key", "FORCE_RUN": "true", "JITTER_MAX_SECONDS": "0"}),
            patch("urllib.request.urlopen") as mock_open,
            patch.object(gk, "run_pytest") as mock_pytest,
        ):
            mock_open.side_effect = [
                make_http_response("NOT VALID JSON"),
                make_http_response(SAMPLE_KATA_JSON),
                make_http_response(SAMPLE_KATA_JSON),
            ]
            mock_pytest.side_effect = [
                (False, "AssertionError: 4 != 5"),
                (True, "4 passed"),
            ]

            gk.main(now_utc=datetime(2026, 12, 27, 10, 0, tzinfo=timezone.utc))
            self.assertEqual(mock_open.call_count, 3)
            self.assertEqual(mock_pytest.call_count, 2)

    def test_cleans_up_broken_dir_when_all_attempts_fail(self) -> None:
        with (
            patch.dict(os.environ, {"GEMINI_API_KEY": "test-key", "FORCE_RUN": "true", "JITTER_MAX_SECONDS": "0"}),
            patch("urllib.request.urlopen", return_value=make_http_response(SAMPLE_KATA_JSON)),
            patch.object(gk, "run_pytest", return_value=(False, "SyntaxError")),
        ):
            with self.assertRaises(RuntimeError):
                gk.main(now_utc=datetime(2026, 12, 27, 10, 0, tzinfo=timezone.utc))
            self.assertFalse((self.tmp_path / "katas" / "001_lru_cache").exists())

    def test_project_topics_json_and_workflow_valid(self) -> None:
        topics = json.loads((PROJECT_ROOT / "topics.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(topics), 15)
        ids = [t["id"] for t in topics]
        self.assertEqual(len(ids), len(set(ids)), "topics.json icinde tekrar eden id var")
        for t in topics:
            for key in ("id", "title", "category", "difficulty", "description", "status"):
                self.assertIn(key, t)
                self.assertTrue(str(t[key]).strip())

        workflow = (PROJECT_ROOT / ".github" / "workflows" / "daily_kata.yml").read_text(encoding="utf-8")
        self.assertIn('cron: "0 5-20 * * *"', workflow)
        self.assertIn("GEMINI_API_KEY", workflow)
        self.assertIn("LLM_MODELS", workflow)
        self.assertIn("has_new_kata == 'true'", workflow)
        self.assertIn("git push origin main", workflow)


if __name__ == "__main__":
    unittest.main(verbosity=2)
