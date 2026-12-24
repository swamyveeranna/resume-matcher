from io import BytesIO
from pathlib import Path

import pytest
from pypdf import PdfWriter
from streamlit.testing.v1 import AppTest

from src.matcher import analyze_match
from src.text_processor import clean_text, extract_text


def test_clean():
    assert clean_text("The Python, and SQL! 2025") == "python sql"


def test_identical():
    assert analyze_match("data science", "data science")[0] == pytest.approx(100)


def test_unrelated():
    assert analyze_match("python sql", "pastry baking")[0] == 0


def test_keywords():
    _, matched, missing = analyze_match("javascript python", "java python docker")
    assert matched == ["python"]
    assert {"java", "docker", "python docker"} <= set(missing)


def test_blank_pdf():
    stream = BytesIO()
    writer = PdfWriter()
    writer.add_blank_page(width=100, height=100)
    writer.write(stream)
    assert extract_text(stream) == ""


def test_invalid_pdf():
    with pytest.raises(ValueError):
        extract_text(BytesIO(b"invalid"))


def test_demo():
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=30).run()
    app.button[1].click().run()
    assert app.warning
    app.button[0].click().run()
    assert not app.exception
    assert 0 < float(app.metric[0].value.rstrip("%")) < 100
