"""Verify approved blank public PDFs and save/reopen fictional local test copies."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json

from pypdf import PdfReader, PdfWriter
from pypdf.generic import IndirectObject


APPROVED = {
    "anchor-medicaid-verification-consent.pdf": (18, "ae453a0f12b91af4496513097f3794980d6e8fab4fdeaa93cb2de37c82342e39"),
    "anchor-tss-referral-fillable.pdf": (82, "3b47b088847a6908bab8288df6d97986d77058175d186dddf50114b95936fdf0"),
    "montana-tss-referral.pdf": (82, "b14c60c0deb7ab3e6abff54911d281869f37016e0a88918a0bd6470186496cd8"),
}


CONTACT_DESIGNEE = {
    "Designated Contact Name": "Anchor Support Service LLC",
    "Designated Contact Phone": "(406) 219-7035",
    "Designated Contact Email": "info@anchorsupportservice.com",
    "Designated Contact Address": "3010 Santa Fe Ct, Suite 208\nMissoula, MT 59808",
}


def verify_forms(root: Path) -> dict:
    results = {}
    for name, (expected_count, expected_hash) in APPROVED.items():
        path = root / "forms" / name
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == expected_hash, f"Unreviewed PDF bytes: {name}"
        reader = PdfReader(path)
        assert not reader.is_encrypted and not reader.trailer.get("/Prev")
        assert data.count(b"%%EOF") == 1 and not list(reader.attachments)
        assert "/AF" not in reader.root_object and "/Metadata" not in reader.root_object
        for object_id in reader.xref.get(0, {}):
            obj = reader.get_object(IndirectObject(object_id, 0, reader))
            if hasattr(obj, "keys"):
                assert not any(key in obj for key in ("/JS", "/JavaScript", "/AA", "/EF", "/AF", "/XFA")), "Unexpected embedded content or action"
                assert obj.get("/S") not in ("/SubmitForm", "/ImportData", "/Launch", "/JavaScript", "/GoToR")
        fields = reader.get_fields() or {}
        assert len(fields) == expected_count
        allowed = CONTACT_DESIGNEE if name == "anchor-tss-referral-fillable.pdf" else {}
        for field_name, field in fields.items():
            assert str(field.get("/DV", "")).strip() in ("", "/Off"), "Unexpected default"
            value = str(field.get("/V", ""))
            assert value == allowed[field_name] if field_name in allowed else value.strip() in ("", "/Off"), f"Unexpected field value: {field_name}"

        widgets = [a.get_object() for page in reader.pages for a in page.get("/Annots", []) if a.get_object().get("/Subtype") == "/Widget"]
        assert all(not int(widget.get("/F", 0)) & (2 | 32) for widget in widgets), "Hidden widget"
        for widget in widgets:
            assert int(widget.get("/F", 0)) & 4, "Widget must print"
            field_name = str(widget.get("/T", ""))
            value = str(widget.get("/V", ""))
            assert value == allowed[field_name] if field_name in allowed else value.strip() in ("", "/Off")
            assert str(widget.get("/AS", "/Off")) == "/Off", "A permission or eligibility choice is selected"

        values = {}
        for field_name, field in fields.items():
            if field.get("/FT") == "/Tx":
                assert not int(field.get("/Ff", 0)) & 1, "Read-only text field"
                values[field_name] = "QA"
            elif field.get("/FT") == "/Btn":
                states = [state for state in field.get("/_States_", []) if state != "/Off"]
                assert states, f"No selectable state: {field_name}"
                values[field_name] = states[0]
        with TemporaryDirectory(prefix="anchor-fictional-forms-") as temp:
            writer = PdfWriter(clone_from=reader)
            writer.update_page_form_field_values(None, values, auto_regenerate=False)
            target = Path(temp) / name
            writer.write(target)
            saved = PdfReader(target).get_fields()
            assert all(str(saved[key].get("/V")) == str(value) for key, value in values.items()), "Saved values did not persist"
        if name != "anchor-medicaid-verification-consent.pdf":
            assert all("Updated 9/21/2026" in page.extract_text() for page in reader.pages)
            assert sum(field.get("/FT") == "/Sig" for field in fields.values()) == 5
            assert fields["Referring Individual Name"]["/FT"] == "/Tx"
            assert fields["Referring Agency Name"]["/FT"] == "/Tx"
        results[name] = {"pages": len(reader.pages), "fields": len(fields), "widgets": len(widgets), "saved_fields_verified": len(values), "client_fields_blank": True, "prefilled_contact_fields": len(allowed), "sha256": expected_hash}
    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    print(json.dumps(verify_forms(parser.parse_args().root), indent=2))
