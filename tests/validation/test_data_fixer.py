from pathlib import Path

from src.core import PageProcessConfig
from src.validation import ADTDataFixer


def test_dry_run_reports_fixes_without_writing_html(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)
    page = Path("page2.html")
    original = b"<body><p>Lesson</p></body>"
    page.write_bytes(original)
    texts = Path("content/i18n/en/texts.json")
    texts.parent.mkdir(parents=True)
    texts.write_text('{"text-2-1":"Lesson"}', encoding="utf-8")
    config = PageProcessConfig(target_dir=Path("."))
    fixer = ADTDataFixer()

    preview = fixer.process_page_range(config, dry_run=True)

    assert preview.success
    assert preview.metadata["total_fixes"] == 1
    assert page.read_bytes() == original

    applied = fixer.process_page_range(config)
    assert applied.success
    assert applied.metadata["total_fixes"] == 1
    assert 'data-id="text-2-1"' in page.read_text(encoding="utf-8")
