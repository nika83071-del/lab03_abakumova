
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


    def check_pin(self, entered_pin):
        """Проверка введённого PIN-кода."""
        return str(entered_pin) == self.__pin

    def deposit(self, amount, entered_pin):
        """Внесение денег на счёт."""
        if not self.check_pin(entered_pin):
            print(" Неверный PIN-код! Операция отклонена.")
            return False
        if not self.__is_active:
            print(" Счёт заблокирован!")
            return False
        if amount <= 0:
            print(f" Сумма должна быть положительной! Получено: {amount}")
            return False
        self.__balance += amount
        print(f" Внесено {amount:.2f} руб. "
              f"Новый баланс: {self.__balance:.2f} руб.")
        return True

    def withdraw(self, amount, entered_pin):
        """Снятие денег со счёта."""
        if not self.check_pin(entered_pin):
            print(" Неверный PIN-код! Операция отклонена.")
            return False
        if not self.__is_active:
            print(" Счёт заблокирован!")
            return False
        if amount <= 0:
            print(f" Сумма должна быть положительной! Получено: {amount}")
            return False
        if amount > self.__balance:
            print(f" Недостаточно средств! На счёте: {self.__balance:.2f} руб.")
            return False
        self.__balance -= amount
        print(f" Снято {amount:.2f} руб. Остаток: {self.__balance:.2f} руб.")
        return True

    def calculate_interest(self, months=12, capitalization=True):
        """Расчёт итогового баланса по вкладу.

        months — срок в месяцах,
        capitalization — True: сложные проценты, False: простые.
        """
        if not self.__is_active:
            print(" Счёт заблокирован, проценты не начисляются.")
            return self.__balance
        rate_per_month = self.__interest_rate / 100 / 12
        if capitalization:
            final_balance = self.__balance * ((1 + rate_per_month) ** months)
        else:
            final_balance = self.__balance * (1 + rate_per_month * months)
        return round(final_balance, 2)

    def calculate_profit(self, months=12, capitalization=True):
        """Расчёт чистой прибыли по вкладу."""
        final = self.calculate_interest(months, capitalization)
        return round(final - self.__balance, 2)

    def transfer(self, target_account, amount, entered_pin):
        """Перевод средств на другой счёт."""
        if not self.withdraw(amount, entered_pin):
            return False
        target_account.balance += amount
        print(f" Переведено {amount:.2f} руб. "
              f"клиенту {target_account.account_holder}")
        return True

    def block(self):
        """Заблокировать счёт."""
        self.__is_active = False
        print(f" Счёт {self.account_holder} заблокирован.")

    def unblock(self, entered_pin):
        """Разблокировать счёт по PIN."""
        if not self.check_pin(entered_pin):
            print(" Неверный PIN-код!")
            return False
        self.__is_active = True
        print(f"🔓 Счёт {self.account_holder} разблокирован.")
        return True

    def compare_with(self, other):
        """Сравнение двух счетов по балансу."""
        print(f"\n--- Сравнение счетов ---")
        print(f"{self.account_holder} ({self._bank_name}): "
              f"{self.__balance:.2f} руб.")
        print(f"{other.account_holder} ({other._bank_name}): "
              f"{other.balance:.2f} руб.")
        if self.__balance > other.balance:
            print(f" Больше средств у: {self.account_holder} "
                  f"(разница {self.__balance - other.balance:.2f} руб.)")
        elif self.__balance < other.balance:
            print(f" Больше средств у: {other.account_holder} "
                  f"(разница {other.balance - self.__balance:.2f} руб.)")
        else:
            print("Балансы счетов равны!")

    def display_info(self):
        """Вывод полной информации о счёте."""
        print(f"\n{'=' * 55}")
        print(f"  Владелец: {self.account_holder}")
        print(f"   Банк: {self._bank_name}")
        print(f"   PIN: {self.pin}")
        print(f"   Баланс: {self.__balance:.2f} руб.")
        print(f"   Ставка: {self.__interest_rate}% годовых")
        print(f"   Статус: "
              f"{'  Активен' if self.__is_active else ' Заблокирован'}")