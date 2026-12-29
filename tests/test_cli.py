import pytest

from rpgutils.cli.main import main
from rpgutils.names.generators import PhoneticGenerator


def test_generate_default_word(capsys):
    main(["names", "generate"])
    word, = capsys.readouterr().out.splitlines()
    assert word.strip()


def test_generate_people(monkeypatch, capsys):
    parts = iter(["ash", "elm", "oak", "ivy", "fir", "bay"])
    monkeypatch.setattr(PhoneticGenerator, "generate", lambda self: next(parts))
    main(["names", "generate", "--language", "elvish", "--type", "person", "--count", "2"])
    assert capsys.readouterr().out.splitlines() == ["Ash Elm Oak", "Ivy Fir Bay"]


@pytest.mark.parametrize("option,value", [
    ("--count", "0"),
    ("--count", "-2"),
    ("--count", "abc"),
    ("--language", "unknown"),
    ("--type", "unknown"),
])
def test_invalid_options(option, value, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["names", "generate", option, value])
    assert exc.value.code == 2
    captured = capsys.readouterr()
    assert not captured.out
    assert option in captured.err
