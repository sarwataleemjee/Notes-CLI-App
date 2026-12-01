import json

import notes_cli


def test_add_and_load_notes(tmp_path, monkeypatch):
    data_file = tmp_path / "notes.json"
    monkeypatch.setattr(notes_cli, "DATA_FILE", str(data_file))

    notes_cli.add_note("Prepare release", "work")

    assert json.loads(data_file.read_text(encoding="utf-8"))[0]["text"] == (
        "Prepare release"
    )
    assert notes_cli.load_notes()[0]["label"] == "work"


def test_list_notes_filters_by_label(tmp_path, monkeypatch, capsys):
    data_file = tmp_path / "notes.json"
    data_file.write_text(
        json.dumps(
            [
                {
                    "text": "Work item",
                    "label": "work",
                    "created": "2026-12-01T00:00:00",
                },
                {
                    "text": "Personal item",
                    "label": "personal",
                    "created": "2026-12-01T00:00:00",
                },
            ]
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(notes_cli, "DATA_FILE", str(data_file))

    notes_cli.list_notes("work")

    assert "Work item" in capsys.readouterr().out
