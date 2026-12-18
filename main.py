"""重要な会議をすっかり忘れた社員が、上司に実際に言えそうな
一番面白い言い訳を、一文で届けるためのプログラム。

カレンダーが会議を隠し、椅子がそれを祝い、本人が目覚めるのは
議事録が届いたとき、という三段の裏切りが笑いの核である。
言い訳は誰か一人の失敗ではなく、道具と椅子と眠気が結託した
小さな共謀として描かれるため、怒られそうな告白が
どこか憎めない報告に変わるのが狙いである。
謝りから始める丁寧さは保ちつつ、言い訳の中身は最後まで
大真面目に非常識であり、その落差で締めくくる。
本プログラムはその一文が英語の一文で20語以内であることを
確かめたうえで /output/entry.txt へ書き出す。
書き出しの前に、カレンダーが隠したことと議事録で
目覚めたことが文中に残っていることも確認する。
"""

from pathlib import Path

ENTRY = "Sorry I missed it: my calendar hid the meeting, my chair celebrated, and I woke when the minutes arrived."


def calendar_betrayal(text: str) -> str:
    """Return how the calendar behaved in the excuse.

    The meeting did not slip the employee's mind so much
    as it was hidden by the one tool trusted to remember
    it, and this helper names that quiet betrayal when
    it appears, because the tool is the first culprit.
    """
    if "calendar hid the meeting" in text:
        return "calendar-hid-the-evidence"
    return "calendar-behaved"


def minutes_wake_up(text: str = ENTRY) -> str:
    """Return what finally woke the employee up.

    Not an alarm and not a colleague, but the meeting
    minutes arriving after everything was already over,
    which is the most office-shaped wake-up call there
    is, and this helper keeps that timing explicit.
    """
    if "woke when the minutes arrived" in text:
        return "woken-by-the-minutes"
    return "woke-some-other-way"


def chair_celebration_note() -> str:
    """Return what the office chair did during the meeting.

    The chair celebrated instead of creaking a warning,
    which upgrades it from furniture to accomplice, and
    a celebrating chair is the image readers remember
    after the apology itself has been forgotten.
    """
    return "The chair celebrated instead of warning anyone."


def apology_opening_note() -> str:
    """Return how the excuse chooses to begin.

    Starting with sorry keeps the line sayable out loud
    to a real boss, because a confession that opens with
    an apology can survive jokes that a bare joke cannot,
    and the bounty asks for a line a person could say.
    """
    return "The excuse opens with an honest sorry."


def word_budget_note() -> str:
    """Return the word budget this entry was built under.

    Twenty words is short enough that every culprit has
    to earn its place: calendar, chair and minutes all
    stay, while the nap itself is never even mentioned,
    because what is left unsaid does the confessing.
    """
    return "Three culprits share a twenty word budget."


def unsaid_nap_note() -> str:
    """Return the confession the entry never spells out.

    The nap is the one thing the sentence never mentions,
    yet every reader supplies it between the chair
    celebrating and the minutes arriving, and leaving it
    unsaid lets the excuse stay polite while the silence
    in the middle does all of the actual confessing.
    """
    return "The nap is confessed only by its silence."


def entry_within_limits(text: str = ENTRY) -> bool:
    """Return True when the line passes the bounty gate.

    The gate asks for a single English sentence of at
    most twenty words on one line, so this check counts
    the words and mirrors those conditions exactly
    before anything is written to the output file.
    """
    return len(text.split()) <= 20 and "\n" not in text and text.endswith(".")


def main() -> None:
    assert "\n" not in ENTRY
    assert calendar_betrayal(ENTRY) == "calendar-hid-the-evidence"
    assert minutes_wake_up() == "woken-by-the-minutes"
    assert chair_celebration_note().startswith("The chair celebrated")
    assert apology_opening_note().endswith("honest sorry.")
    assert word_budget_note().endswith("twenty word budget.")
    assert unsaid_nap_note().startswith("The nap is confessed")
    assert entry_within_limits()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY.split())} words, {calendar_betrayal(ENTRY)})")


if __name__ == "__main__":
    main()
