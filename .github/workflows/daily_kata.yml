import http.client
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

TOPICS_PATH = Path("topics.json")
ROOT_README_PATH = Path("README.md")
API_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")

MAX_ATTEMPTS = 3
API_MAX_RETRIES = 5
PYTEST_TIMEOUT_SECONDS = 30
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}
REQUIRED_KATA_KEYS = ("solution_code", "test_code", "kata_readme")
REQUIRED_TOPIC_KEYS = ("slug", "title", "category", "difficulty", "description")


def set_github_output(key: str, value: str) -> None:
    """GitHub Actions adimlari arasinda tek satirlik guvenli cikti yazar."""
    output_file = os.getenv("GITHUB_OUTPUT")
    if output_file:
        clean_value = str(value).replace("\r", " ").replace("\n", " ").strip()
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"{key}={clean_value}\n")


def extract_json_object(raw_content: str) -> dict:
    """Model yanitindan (varsa dis markdown kod blogunu temizleyerek) JSON nesnesi cikarir."""
    cleaned = raw_content.strip()
    if not cleaned:
        raise ValueError("Model bos yanit dondurdu.")

    # Oncelikle ham metni dogrudan JSON olarak parse etmeyi dene
    # (kata_readme icindeki ```python ...``` bloklarindan etkilenmemek icin).
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        stripped = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        stripped = re.sub(r"\s*```$", "", stripped).strip()
        start = stripped.find("{")
        end = stripped.rfind("}")
        if start == -1 or end == -1 or end <= start:
            raise
        parsed = json.loads(stripped[start : end + 1])

    if not isinstance(parsed, dict):
        raise ValueError("Model ciktisi JSON nesnesi degil.")
    return parsed


def call_gemini_json(messages: list[dict], temperature: float = 0.2) -> dict:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY ortam degiskeni tanimli degil!")

    payload = {
        "model": DEFAULT_MODEL,
        "messages": messages,
        "temperature": temperature,
        "response_format": {"type": "json_object"},
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    body = None
    for retry in range(1, API_MAX_RETRIES + 1):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="ignore")
            if exc.code in RETRYABLE_STATUS_CODES and retry < API_MAX_RETRIES:
                wait_seconds = 5 * (2 ** (retry - 1))
                print(
                    f"Gemini API gecici hata ({exc.code}), "
                    f"{wait_seconds} sn beklenip tekrar denenecek ({retry}/{API_MAX_RETRIES})...",
                    flush=True,
                )
                time.sleep(wait_seconds)
                continue
            raise RuntimeError(f"Gemini API hatasi ({exc.code}): {err_body}") from exc
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as exc:
            if retry < API_MAX_RETRIES:
                wait_seconds = 5 * (2 ** (retry - 1))
                print(
                    f"Baglanti/zaman asimi hatasi ({exc}), "
                    f"{wait_seconds} sn beklenip tekrar denenecek ({retry}/{API_MAX_RETRIES})...",
                    flush=True,
                )
                time.sleep(wait_seconds)
                continue
            raise RuntimeError(f"Gemini API baglanti hatasi: {exc}") from exc

    choices = body.get("choices") if isinstance(body, dict) else None
    if not choices or not isinstance(choices, list):
        raise ValueError(f"Beklenmeyen API yanit yapisi: {body}")

    message = choices[0].get("message") if isinstance(choices[0], dict) else None
    raw_content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(raw_content, str):
        raise ValueError("Model yanitinda metin icerigi bulunamadi.")

    return extract_json_object(raw_content)


def sanitize_slug(raw_slug: str) -> str:
    slug = re.sub(r"[^a-z0-9_]+", "_", raw_slug.lower()).strip("_")
    return slug[:40] or "custom_kata"


def invent_new_topic(existing_topics: list[dict]) -> dict:
    """topics.json tukendiginde Gemini ile benzersiz yeni bir kata konusu uretir."""
    existing_titles = {t["title"].strip().lower() for t in existing_topics if "title" in t}
    existing_ids = {t["id"] for t in existing_topics if "id" in t}
    next_num = len(existing_topics) + 1

    messages = [
        {
            "role": "system",
            "content": (
                "Sen kidemli bir yazilim muhendisisin. Algoritmalar, veri yapilari, sistem tasarimi, "
                "dagitik sistemler veya Python muhendisligi alaninda tek dosyalik (standart kutuphane ile "
                "yazilabilir) benzersiz bir kodlama katasi oner. "
                "SADECE su 5 string anahtara sahip duz bir JSON dondur:\n"
                '{"slug": "kisa_snake_case", "title": "...", "category": "...", "difficulty": "Easy|Medium|Hard", "description": "Turkce kisa aciklama"}'
            ),
        },
        {
            "role": "user",
            "content": (
                "Daha once yapilan konular:\n"
                + "\n".join(f"- {t['title']}" for t in existing_topics[-50:])
                + "\n\nBunlardan farkli, pratik ve mulakatlarda degerli yeni bir konu oner."
            ),
        },
    ]

    last_error = ""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            topic_data = call_gemini_json(messages, temperature=0.7)
            missing = [
                k for k in REQUIRED_TOPIC_KEYS
                if not isinstance(topic_data.get(k), str) or not topic_data[k].strip()
            ]
            if missing:
                raise ValueError(f"Yeni konu uretiminde eksik alanlar: {', '.join(missing)}")

            title = topic_data["title"].strip()
            if title.lower() in existing_titles:
                raise ValueError(f"Tekrar eden konu onerildi: {title}")

            slug = sanitize_slug(topic_data["slug"])
            candidate_id = f"{next_num:03d}_{slug}"
            suffix = 2
            while candidate_id in existing_ids or (Path("katas") / candidate_id).exists():
                candidate_id = f"{next_num:03d}_{slug}_{suffix}"
                suffix += 1

            new_item = {
                "id": candidate_id,
                "title": title,
                "category": topic_data["category"].strip(),
                "difficulty": topic_data["difficulty"].strip(),
                "description": topic_data["description"].strip(),
                "status": "pending",
            }
            existing_topics.append(new_item)
            return new_item
        except (ValueError, json.JSONDecodeError) as exc:
            last_error = str(exc)
            print(f"Yeni konu uretimi deneme {attempt} hatasi: {exc}", flush=True)
            messages.append(
                {
                    "role": "user",
                    "content": (
                        f"Onceki oneri gecersizdi ({exc}). Lutfen listede olmayan farkli bir konu sec "
                        've SADECE "slug", "title", "category", "difficulty", "description" anahtarli JSON dondur.'
                    ),
                }
            )

    raise RuntimeError(f"Yeni konu {MAX_ATTEMPTS} denemede uretilemedi: {last_error}")


def get_or_create_next_topic(topics: list[dict]) -> dict:
    for item in topics:
        if item.get("status") == "pending":
            return item
    print("Bekleyen konu kalmadi; Gemini ile yeni konu uretiliyor...", flush=True)
    return invent_new_topic(topics)


def run_pytest(test_file: Path, timeout: int = PYTEST_TIMEOUT_SECONDS) -> tuple[bool, str]:
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-v", str(test_file)],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        partial_out = (exc.stdout or "") + "\n" + (exc.stderr or "")
        return (
            False,
            f"Pytest {timeout} saniye zaman asimina ugradi (muhtemel sonsuz dongu).\n{partial_out}".strip(),
        )

    output = (result.stdout + "\n" + result.stderr).strip()
    return result.returncode == 0, output


def update_root_readme(item: dict) -> None:
    if not ROOT_README_PATH.exists():
        return

    content = ROOT_README_PATH.read_text(encoding="utf-8")
    marker = "<!-- KATA_LIST -->"
    placeholder = "*İlk otomatik kata bekleniyor...*"
    new_entry = (
        f"- **[{item['title']}](./katas/{item['id']}/)** "
        f"`{item['category']}` · `{item['difficulty']}` — {item['description']}"
    )

    if new_entry in content:
        return

    content = content.replace(f"{placeholder}\n", "")
    content = content.replace(placeholder, "")
    if marker in content:
        content = content.replace(marker, f"{marker}\n{new_entry}", 1)
    else:
        content = content.rstrip() + f"\n\n{new_entry}\n"

    ROOT_README_PATH.write_text(content, encoding="utf-8")


def main() -> None:
    if not TOPICS_PATH.exists():
        raise FileNotFoundError("topics.json bulunamadi.")

    topics = json.loads(TOPICS_PATH.read_text(encoding="utf-8"))
    item = get_or_create_next_topic(topics)

    print(f"Secilen kata: {item['id']} — {item['title']} (Model: {DEFAULT_MODEL})", flush=True)

    system_prompt = (
        "Sen kidemli bir algoritma ve sistem muhendisisin. "
        "Verilen konu icin temiz, tip etiketli (type hints), uretim kalitesinde bir Python katasi uret. "
        "KESIN KURALLAR:\n"
        "1. solution.py icinde SADECE Python 3.11 standart kutuphanelerini kullan. Harici paket KULLANMA.\n"
        "2. test_solution.py icinde pytest ile en az 4 kapsamli birim testi yaz (normal senaryo + uc durumlar / edge cases). "
        "Import icin test dosyasinin en ustune 'import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))' ekle ve 'from solution import ...' kullan.\n"
        "3. Zamanla ilgili algoritmalarda gercek time.sleep kullanma; test edilebilirlik icin saat/zaman fonksiyonu (clock) enjekte et.\n"
        "4. README.md dosyasini Turkce yaz: problem ozeti, yaklasim, Big-O zaman/bellek karmasikligi ve kullanim ornegi icersin.\n"
        "5. SADECE asagidaki tam 3 string anahtara sahip duz JSON dondur:\n"
        '{"solution_code": "...", "test_code": "...", "kata_readme": "..."}'
    )

    user_prompt = (
        f"Kata ID: {item['id']}\n"
        f"Baslik: {item['title']}\n"
        f"Kategori: {item['category']}\n"
        f"Zorluk: {item['difficulty']}\n"
        f"Aciklama: {item['description']}\n\n"
        "Tum testlerin deterministik ve hatasiz gectiginden emin ol."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    kata_dir = Path("katas") / item["id"]
    kata_dir.mkdir(parents=True, exist_ok=True)
    test_file = kata_dir / "test_solution.py"

    passed = False
    last_error = ""

    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"--- Deneme {attempt}/{MAX_ATTEMPTS} ---", flush=True)
        try:
            generated = call_gemini_json(messages)
            missing = [
                k for k in REQUIRED_KATA_KEYS
                if k not in generated or not isinstance(generated[k], str) or not generated[k].strip()
            ]
            if missing:
                raise ValueError(f"Eksik veya bos alanlar: {', '.join(missing)}")
        except (ValueError, json.JSONDecodeError) as exc:
            print(f"Deneme {attempt} JSON/format hatasi: {exc}. Tekrar deneniyor...", flush=True)
            last_error = str(exc)
            messages.append(
                {
                    "role": "user",
                    "content": (
                        f"Onceki yanitin format hatasi verdi: {exc}. "
                        'SADECE "solution_code", "test_code", "kata_readme" anahtarlarina sahip duz JSON dondur.'
                    ),
                }
            )
            continue

        (kata_dir / "solution.py").write_text(generated["solution_code"].strip() + "\n", encoding="utf-8")
        (kata_dir / "test_solution.py").write_text(generated["test_code"].strip() + "\n", encoding="utf-8")
        (kata_dir / "README.md").write_text(generated["kata_readme"].strip() + "\n", encoding="utf-8")

        passed, test_output = run_pytest(test_file)
        if passed:
            print(f"Basarili! Tum pytest testleri {attempt}. denemede gecti.", flush=True)
            break

        print(f"Deneme {attempt} pytest basarisiz oldu, hata modele geri gonderiliyor...", flush=True)
        last_error = test_output
        messages.append({"role": "assistant", "content": json.dumps(generated, ensure_ascii=False)})
        messages.append(
            {
                "role": "user",
                "content": (
                    "Pytest asagidaki hatayi verdi. Hatayi analiz et, solution.py veya test_solution.py "
                    'dosyalarini duzelt ve "solution_code", "test_code", "kata_readme" anahtarlariyla '
                    f"guncel JSON'u dondur:\n\n{test_output[-2000:]}"
                ),
            }
        )

    if not passed:
        shutil.rmtree(kata_dir, ignore_errors=True)
        raise RuntimeError(f"{MAX_ATTEMPTS} denemede basarili olunamadi:\n{last_error}")

    item["status"] = "completed"
    TOPICS_PATH.write_text(
        json.dumps(topics, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    update_root_readme(item)

    set_github_output("kata_id", item["id"])
    set_github_output("kata_title", item["title"])
    set_github_output("kata_category", item["category"])

    print(f"Kata hazir ve testlerden gecti: {kata_dir}", flush=True)


if __name__ == "__main__":
    main()
