# Bank-Account-Class-2

A Python implementation of a `BankAccount` class built in four progressive phases: data security, transaction history, operator overloading, and type conversion / boolean evaluation.

## File

- `bank_account_final.py` — the complete implementation with a `main()` test runner.

## Features

### Phase 1 — Base structure & data security
- `BankAccount(owner, balance)` constructor; `owner` is public.
- `balance` is managed through `@property` / `@balance.setter` and can never be negative.
- `deposit(amount)` — rejects zero or negative amounts.
- `withdraw(amount)` — rejects zero/negative amounts and insufficient funds.

### Phase 2 — Transaction history (list-like behavior)
- Every successful deposit/withdraw is recorded as a string in an internal history list.
- `history` property returns a **copy** to prevent external mutation.
- `__len__` returns the number of transactions.
- `__getitem__` allows indexing into the history (e.g. `account[0]`).

### Phase 3 — Operator overloading
- `__str__` → `"Account [owner] | Balance: [amount] Toman"`
- `__repr__` → valid constructor syntax, e.g. `BankAccount('Ali', 5000)`
- `__eq__` / `__lt__` → compare accounts by balance only
- `__add__` → returns a new `BankAccount` with combined owner (`"Ali & Reza"`) and summed balance
- `__iadd__` → `account += 1000` delegates to `deposit(1000)`

### Phase 4 — Type conversion & boolean state
- `is_active` flag (default `True`); `close_account()` sets it to `False`.
- The balance setter rejects any change when the account is inactive with `"Account is blocked"` (checked **before** the negative-value check).
- `__float__` → `float(account)` returns the balance as a float.
- `__bool__` → `False` if the account is inactive **or** balance is zero; otherwise `True`.

## Usage

```python
from bank_account_final import BankAccount

acc = BankAccount("Ali", 5000)
acc.deposit(2000)
acc.withdraw(1000)

print(acc)            # Account Ali | Balance: 6000 Toman
print(acc.history)    # ['Deposit: 2000', 'Withdraw: 1000']
print(len(acc))       # 2
print(acc[0])         # Deposit: 2000