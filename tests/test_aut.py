import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.app import authenticate

def test_authenticate_ok():
    user = authenticate("admin", "admin123")
    assert user is not None
    assert user["username"] == "admin"

def test_authenticate_fail_wrong_password():
    assert authenticate("admin", "wrong") is None

def test_authenticate_fail_no_user():
    assert authenticate("ghost", "x") is None
