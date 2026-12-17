from agents.classifier import Classifier
def test_urgent():
    e: dict[str, object] = {"id":"1","from":"boss@x.com","subject":"URGENT deck by today","body":"urgent please"}
    assert Classifier().classify_one(e)["category"]=="Urgent"
def test_spam():
    e: dict[str, object] = {"id":"2","from":"win@x.com","subject":"You won lottery","body":"click now claim prize"}
    assert Classifier().classify_one(e)["category"]=="Spam"
def test_fyi():
    e: dict[str, object] = {"id":"3","from":"team@x.com","subject":"FYI office closed","body":"just fyi"}
    assert Classifier().classify_one(e)["category"]=="FYI"
