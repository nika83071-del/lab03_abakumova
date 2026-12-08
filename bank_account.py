
class BankAccount:
    """Класс банковского счёта для расчёта процентов и баланса."""

    def __init__(self, account_holder, bank_name, initial_balance, pin,
                 interest_rate, is_active=True):
        self.account_holder = account_holder          # public
        self._bank_name = ""                          # protected
        self.__balance = 0                            # private
        self.__pin = ""                               # private
        self.__interest_rate = 0                      # private
        self.__is_active = is_active                  # private
        # Валидация через сеттеры (инварианты)
        self.bank_name = bank_name
        self.balance = initial_balance
        self.pin = pin
        self.interest_rate = interest_rate

    # === ГЕТТЕРЫ ===
    @property
    def bank_name(self):
        """Возвращает название банка."""
        return self._bank_name

    @property
    def balance(self):
        """Возвращает текущий баланс."""
        return self.__balance

    @property
    def pin(self):
        """Возвращает PIN-код в замаскированном виде."""
        return "****"

    @property
    def interest_rate(self):
        """Возвращает процентную ставку."""
        return self.__interest_rate

    @property
    def is_active(self):
        """Возвращает статус счёта."""
        return self.__is_active

    # === СЕТТЕРЫ С ИНВАРИАНТАМИ ===
    @bank_name.setter
    def bank_name(self, value):
        """Инвариант: название банка — непустая строка."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название банка не может быть пустым!")
        self._bank_name = value.strip().title()

    @balance.setter
    def balance(self, value):
        """Инвариант: баланс >= 0."""
        if value < 0:
            raise ValueError(
                f"Баланс не может быть отрицательным! Получено: {value}")
        self.__balance = value

    @pin.setter
    def pin(self, value):
        """Инвариант: PIN — ровно 4 цифры."""
        value_str = str(value)
        if not value_str.isdigit() or len(value_str) != 4:
            raise ValueError(
                f"PIN должен состоять ровно из 4 цифр! Получено: {value}")
        self.__pin = value_str

    @interest_rate.setter
    def interest_rate(self, value):
        """Инвариант: процентная ставка от 0 до 100."""
        if value < 0 or value > 100:
            raise ValueError(
                f"Процентная ставка должна быть от 0 до 100! Получено: {value}")
        self.__interest_rate = value