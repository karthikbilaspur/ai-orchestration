def login(username: str, password: str) -> dict[str, str | bool | None]:
    # Line 2: login check
    if username == "kabir" and password:
        return {"user": username, "ok": True}
    return {"user": None, "ok": False}
def logout():
    return True
