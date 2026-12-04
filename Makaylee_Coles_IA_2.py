#collect data
name = input("Enter participant name: ")
p_type = input("Enter s for student, e for employee, or g for guest: ")
day = int(input("Enter registration day (1-7): "))
workshop = input("Attend the optional workshop (y/n)? ")
evening = input("Attend the evening session (y/n)? ")

#processing base fee and type display
if p_type == 's':
    base = 45.00
    p_display = "Student"
elif p_type == 'e':
    base = 70.00
    p_display = "Employee"
else:
    base = 95.00
    p_display = "Guest"

#processing early discount
discount = 0.00
if p_type == 's' and (day == 1 or day == 2):
    discount = base * 0.20
elif p_type == 'e' and (day == 1 or day == 2 or day == 3):
    discount = base * 0.10

#processing workshop fee
if workshop == 'y':
    work_fee = 30.00
else:
    work_fee = 0.00

#processing parking fee using required compound boolean expression
if evening == 'y' and workshop == 'y' and (p_type == 's' or p_type == 'e'):
    park_fee = 0.00
elif evening == 'y':
    park_fee = 12.00
else:
    park_fee = 0.00

#calculate final cost
final_cost = base - discount + work_fee + park_fee

#determine category
if final_cost <= 60.00:
    category = "Budget Registration"
elif final_cost > 60.00 and final_cost <= 100.00:
    category = "Standard Registration"
else:
    category = "Premium Registration"

#output results matching parking2.py print formatting
print("\nParticipant:", name)
print("Participant type:", p_display)
print("Base registration fee: $", format(base, '.2f'), sep='')
print("Early-registration discount: $", format(discount, '.2f'), sep='')
print("Workshop fee: $", format(work_fee, '.2f'), sep='')
print("Evening parking fee: $", format(park_fee, '.2f'), sep='')
print("Final registration cost: $", format(final_cost, '.2f'), sep='')
print("Registration category:", category)