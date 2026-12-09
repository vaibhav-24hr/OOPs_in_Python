# Python Object-Oriented Programming

class Employee:
    def __init__(self,first, last, pay):
        self.first = first
        self.pay = pay
        self.last = last
        self.email = first + '.' + last + '@company.com'
        
        
    def fullName(self):
      return '{} {}'.format(self.first , self.last)  

emp_1 = Employee('Vaibhav' , 'Adesara' , 101000)
emp_2 = Employee('Test' , 'user0' , 6000)

# print(emp_1.email)
# print(emp_2.email)
print(Employee.fullName(emp_1))
print(emp_1.fullName())