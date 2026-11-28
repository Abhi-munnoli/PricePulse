from types import SimpleNamespace
from backend.app.security import hash_password, verify_password, create_token, read_token
from backend.app.pricing import optimize_price

def test_password_hash():
    encoded=hash_password("example-password")
    assert verify_password("example-password",encoded)
    assert not verify_password("wrong",encoded)

def test_token_roundtrip():
    token=create_token("admin")
    assert read_token(token)=="admin"

def test_optimizer_respects_limits():
    p=SimpleNamespace(stock=20,min_price=100,max_price=300,cost_price=120,current_price=180,competitor_price=190,category="Home")
    result=optimize_price(p,"profit",10)
    assert 162 <= result["recommended_price"] <= 198
    assert result["recommended_price"] >= p.cost_price
    assert result["expected_profit"] >= 0

def test_zero_stock_rejected():
    p=SimpleNamespace(stock=0,min_price=100,max_price=300,cost_price=120,current_price=180,competitor_price=190,category="Home")
    try:
        optimize_price(p)
        assert False
    except ValueError:
        assert True
