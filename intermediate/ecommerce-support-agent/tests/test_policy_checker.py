from typing import Any

from agents.policy_checker import PolicyChecker


def test_broken_allowed():
    o: dict[str, Any] = {"message":"product broken","days_since_delivery":2,"has_bill":True}
    assert PolicyChecker().run("Refund", o)["verdict"]=="ALLOWED"
def test_late_denied():
    o: dict[str, Any] = {"message":"changed my mind, don't like it","days_since_delivery":20,"has_bill":False}
    assert PolicyChecker().run("Refund", o)["verdict"]=="DENIED"
