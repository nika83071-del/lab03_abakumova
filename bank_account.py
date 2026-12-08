class BankAccount:
    """Класс банковского счёта для расчёта процентов и баланса."""

    def __init__(self, account_holder, bank_name, initial_balance, pin,
                 interest_rate, is_active=True):
        self.account_holder = account_holder
        self._bank_name = bank_name
        self.__balance = initial_balance
        self.__pin = pin
        self.__interest_rate = interest_rate
        self.__is_active = is_active