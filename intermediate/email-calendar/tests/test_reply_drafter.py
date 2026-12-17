from agents.reply_drafter import ReplyDrafter
def test_draft_urgent():
    e={"subject":"Deck needed","category":"Urgent"}
    out=ReplyDrafter().draft_one(e)
    assert "DRAFT" in out["draft"]
def test_no_draft_for_fyi():
    e={"subject":"FYI","category":"FYI"}
    assert ReplyDrafter().draft_one(e)["draft"]==""
