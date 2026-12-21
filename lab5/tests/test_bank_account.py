import pytest
from app.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


def test_default_balance():
    acc = BankAccount()
    assert acc.get_balance() == 0


def test_initial_balance(account):
    assert account.get_balance() == 100


@pytest.mark.parametrize("initial", [-1, 1.5])
def test_invalid_initial_balance(initial):
    with pytest.raises(ValueError):
        BankAccount(initial)


def test_deposit(account):
    account.deposit(50)
    assert account.get_balance() == 150


def test_withdraw_full_balance(account):
    account.withdraw(100)
    assert account.get_balance() == 0


@pytest.mark.parametrize("amount,expected", [(100, True), (101, False)])
def test_can_withdraw(account, amount, expected):
    assert account.can_withdraw(amount) is expected


def test_withdraw_insufficient_funds(account):
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.get_balance() == 100


@pytest.mark.parametrize("amount", [0, -1, 1.5])
def test_invalid_amounts(account, amount):
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)
    with pytest.raises(ValueError):
        account.can_withdraw(amount)
    assert account.get_balance() == 100