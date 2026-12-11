#employeeIdentification.py



"""This program writes a class Employee with attributes, properties, and methods and it prints the employee's name
identification, year, sick days, and vacation days"""



class Employee:
    
    def __init__(self, name, identification, month, day, year, sickDays, vacationDays):
        self.Name = name
        self.Identification = identification
        self.Month = month
        self.Day = day
        self.Year = year
        self.SickDays = sickDays
        self.VacationDays = vacationDays
        

    @property
    def Month(self):
        return self._month
    
    @Month.setter
    def Month(self, month):
        if 1 <= month <= 12:
            self._month = month
            
        else:
            raise ValueError("Month must be between 1-12")
            
            
    @property
    def Day(self):
        return self._day
    
    @Day.setter
    def Day(self, day):
        if 1 <= day <= 31:
            self._day = day
            
        else:
            raise ValueError("Day must be between 1-31")
            
    @property
    def Year(self):
        return self._year
    
    @Year.setter
    def Year(self, year):
        if year > 1900:
            self._year = year
            
        else: 
            raise ValueError("Year must be over 1900")
            
    @property
    def SickDays(self):
        return self._sickDays
    
    @SickDays.setter
    def SickDays(self, sickDays):
        if sickDays >= 0:
            self._sickDays = sickDays
        
        else:
            raise ValueError("Sick days cannot be negative")
            
    @property
    def VacationDays(self):
        return self._vacationDays
    
    @VacationDays.setter
    def VacationDays(self, vacationDays):
        if vacationDays >= 0:
            self._vacationDays = vacationDays
            
        else:
            raise ValueError("vacation days cannot be negative")
            
            
    def __repr__(self):
        return (f"{self.Name}, {self.Identification}, {self.Month}/{self.Day}/{self.Year}, {self.SickDays} sick days, {self.VacationDays} vacation days")
    
    def UseSickDays(self):
        if self.SickDays > 0:
            self.SickDays -= 1
            
    def UseVacationDays(self):
        if self.VacationDays > 0:
            self.VacationDays -= 1
            
            
employee1 = Employee("John Scott", 12345, 3, 15, 1990, 8, 10)
employee2 = Employee("Sarah Smith", 67891, 9, 4, 1991, 3, 5)
employee3 = Employee("Jill Summers", 23456, 1, 19, 1982, 4, 18)


print(employee1)
print()
print(employee2)
print()
print(employee3)

employee1.UseSickDays()
employee1.UseSickDays()
employee1.UseVacationDays()

print()
print(employee1)

                
                
    