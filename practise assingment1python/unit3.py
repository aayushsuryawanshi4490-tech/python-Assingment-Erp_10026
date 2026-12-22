# Unit 3: Object-Oriented Programming in Python
# Question 3.1 :- Design a BankAccount class with private balance
# ( __balance ), protected account number, transaction
# history list, and class variables tracking total accounts and
# bank interest rate. Implement deposit() , withdraw()
# (with overdraft protection), transfer() between two
# account objects, @classmethod to update interest rate, and
# @staticmethod to validate account numbers. Build an
# interactive CLI menu to manage multiple accounts

# code
class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self._account_no = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit Successful")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer Successful")
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account(acc_no):
        return len(str(acc_no)) == 10 and str(acc_no).isdigit()

accounts = {}

while True:
    print("\n1.Create Account")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Transfer")
    print("5.Show Balance")
    print("6.Update Interest")
    print("7.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        acc = input("Enter 10 digit account number: ")
        if BankAccount.validate_account(acc) and acc not in accounts:
            balance = float(input("Enter opening balance: "))
            accounts[acc] = BankAccount(acc, balance)
            print("Account Created")

    elif ch in [2, 3, 5]:
        acc = input("Enter account number: ")

        if acc in accounts:
            if ch == 2:
                accounts[acc].deposit(float(input("Amount: ")))
            elif ch == 3:
                accounts[acc].withdraw(float(input("Amount: ")))
            else:
                accounts[acc].show_balance()
        else:
            print("Account Not Found")

    elif ch == 4:
        a = input("Sender account: ")
        b = input("Receiver account: ")

        if a in accounts and b in accounts:
            accounts[a].transfer(
                accounts[b], float(input("Amount: ")))
        else:
            print("Account Not Found")

    elif ch == 6:
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest(rate)
        print("Rate Updated")

    elif ch == 7:
        break

print("Total Accounts:", BankAccount.total_accounts)


# Qestion 3.2 :- Create a base class Employee with attributes ( emp_id ,
# name , department , base_salary ) and methods
# calculate_salary() and display_info() . Derive
# three subclasses: FullTimeEmployee (adds HRA, DA,
# bonus), PartTimeEmployee (hourly rate × hours worked),
# and Intern (fixed stipend with attendance factor). Override
# methods appropriately, store mixed objects in a list, and
# generate a polymorphic monthly payroll report with total
# expenditure.

# code
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, salary, hra, da, bonus):
        super().__init__(emp_id, name, department, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = [
    FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Aman", "HR", 200, 80),
    Intern(103, "Ravi", "IT", 10000, 90)
]

total = 0

print("----- MONTHLY PAYROLL -----")

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("Total Expenditure:", total)
