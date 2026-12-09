# Python Object-Oriented Programming


class Employee:

    raise_amount = 1.04

    def __init__(self, first, last, pay):
        # Instance Variables
        self.first = first
        self.pay = pay
        self.last = last
        self.email = first + "." + last + "@company.com"

    def fullName(self):
        return "{} {}".format(self.first, self.last)

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)


class Developer(Employee):
    raise_amount = 1.24

    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang


class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print("-->", emp.fullName())


dev_1 = Developer("Vaibhav", "Adesara", 150000, "SWE")
dev_2 = Developer("Maulik", "Tailor", 175000, "Python")

mgr_1 = Manager("Harsh", "Gondaliya", 190000, [dev_1])

print(mgr_1.email)
mgr_1.add_emp(dev_2)
mgr_1.remove_emp(dev_1)
mgr_1.print_emps()


# Instance Off
print(isinstance(mgr_1, Developer))  # False
print(isinstance(mgr_1, Employee))  # True

# SubCLassOff
print(issubclass(Manager, Developer))  # False
print(issubclass(Manager, Employee))  # True
