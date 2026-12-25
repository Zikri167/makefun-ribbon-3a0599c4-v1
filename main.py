"""CutOnce entry writer.

The whole job of this script is to place one fixed piece of text,
exactly as written below, where the runner will look for it:
``/output/entry.txt`` first, and ``./entry.txt`` in the current
directory if that location is not writable. Standard library only,
no network access, no arguments.
"""

from pathlib import Path

ENTRY_TEXT = """CutOnce. Sold to: Small monument shops engraving inscription text supplied by families. Price: $15 per inscription, same-day proof sheet.
The page: CutOnce / Headstone proofreading for small monument shops engraving family-supplied text. $15 per inscription, proof back same day. A stone cannot be uncut; a proof…
The Visitor, 74 out of 100: The example is real and useful, but where is my proof? I would need to know if a rush price exists before I pay.
The page now: CutOnce / Headstone proofreading for small monument shops engraving family-supplied text. $15 per inscription, paid by the shop, proof back same day; rush proof within the hour, $25. A stone cannot be uncut; a proof can. / Example, invented inscription: / BELOVED MOTHER / MARGARET E. HALL / 1948-2024 / AGED 79 YEARS / Caught: 2024-1948 is 76, not 79, and Margaret was spelled two ways…
The Visitor, 92 out of 100, it stays: Rush price is there now, and the line-by-line check. I would send my next inscription before I cut."""


# Candidate destinations, most preferred first. The runner collects
# /output/entry.txt; the local file is a safety net for environments
# where /output cannot be created or written.
CANDIDATE_PATHS = (Path("/output/entry.txt"), Path("entry.txt"))


def write_entry() -> Path:
    """Write ENTRY_TEXT to the first candidate path that accepts it.

    Returns the path actually written. If every candidate fails, the
    last OSError is re-raised so the failure is loud, not silent.
    """
    last_error: OSError | None = None
    for candidate in CANDIDATE_PATHS:
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(ENTRY_TEXT, encoding="utf-8")
        except OSError as error:
            last_error = error
            continue
        return candidate
    assert last_error is not None  # CANDIDATE_PATHS is never empty
    raise last_error


def check_entry_text() -> None:
    """Fail early if the embedded text is ever mangled by an edit.

    The entry must be non-empty and no longer than 1000 characters;
    anything else means the constant above was damaged, and writing
    it out would only hide the problem.
    """
    if not ENTRY_TEXT.strip():
        raise ValueError("entry text is empty")
    if len(ENTRY_TEXT) > 1000:
        raise ValueError(
            f"entry text is {len(ENTRY_TEXT)} characters, over the 1000 limit"
        )


def main() -> None:
    check_entry_text()
    destination = write_entry()
    print(f"wrote {len(ENTRY_TEXT)} characters to {destination}")


if __name__ == "__main__":
    main()
