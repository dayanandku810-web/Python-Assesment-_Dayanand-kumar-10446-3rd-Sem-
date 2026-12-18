#  Unit: 3 | Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, acc_no: str, owner: str, balance: float = 0.0, overdraft_limit: float = 0.0):
        if not self.validate_account_number(acc_no):
            raise ValueError("Account number must be 6-12 alphanumeric characters.")
        self._acc_no = acc_no
        self.owner = owner
        self.__balance = float(balance)
        self.overdraft_limit = float(overdraft_limit)
        self.history: list[str] = [f"OPEN balance={self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return acc_no.isalnum() and 6 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self.history.append(f"DEPOSIT +{amount:.2f} -> {self.__balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.__balance - amount < -self.overdraft_limit:
            raise ValueError("Exceeded overdraft limit.")
        self.__balance -= amount
        self.history.append(f"WITHDRAW -{amount:.2f} -> {self.__balance:.2f}")

    def transfer(self, target: "BankAccount", amount: float) -> None:
        self.withdraw(amount)
        target.deposit(amount)
        self.history.append(f"TRANSFER_OUT -{amount:.2f} to {target._acc_no}")
        target.history.append(f"TRANSFER_IN +{amount:.2f} from {self._acc_no}")


def main() -> None:
    accounts: dict[str, BankAccount] = {}

    while True:
        print(f"\nAccounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate*100:.2f}%")
        print("1. Create account  2. Deposit  3. Withdraw  4. Transfer  5. History  6. Update rate  0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "0":
                break
            if ch == "1":
                acc_no = input("Account No (6-12 alnum): ").strip()
                owner = input("Owner: ").strip()
                bal = float(input("Initial balance: ").strip())
                od = float(input("Overdraft limit: ").strip())
                accounts[acc_no] = BankAccount(acc_no, owner, bal, od)
                print("Account created.")
            elif ch == "2":
                acc = accounts[input("Acc No: ").strip()]
                acc.deposit(float(input("Amount: ").strip()))
            elif ch == "3":
                acc = accounts[input("Acc No: ").strip()]
                acc.withdraw(float(input("Amount: ").strip()))
            elif ch == "4":
                src = accounts[input("From Acc: ").strip()]
                dst = accounts[input("To Acc: ").strip()]
                src.transfer(dst, float(input("Amount: ").strip()))
            elif ch == "5":
                acc = accounts[input("Acc No: ").strip()]
                print(f"Owner: {acc.owner} | Balance: {acc.balance:.2f}")
                for entry in acc.history:
                    print(" ", entry)
            elif ch == "6":
                BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ").strip()))
        except (KeyError, ValueError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()