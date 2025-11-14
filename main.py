# Students, their clubs
glee = {'galang', 'sabanal', 'amoyo', 'riofrio', 'rebadulla'}
volleyball = {'rebadulla', 'bidayan', 'nardo', 'brodhagen'}
math = {'cabatingan', 'rebadulla', 'sabanal', 'gonzales'}
commarts = {'nardo', 'sangreo', 'brodhagen', 'precones'}
art = {'rebadulla', 'garabiles', 'yao', 'evangelista'}

# One club
all_students = glee | volleyball | math | commarts | art

# Both in glee and volleyball
glee_and_volleyball = glee & volleyball

# Students in each club only
only_glee = glee - (volleyball | math | commarts | art)
only_volleyball = volleyball - (glee | math | commarts | art)
only_math = math - (glee | volleyball | commarts | art)
only_commarts = commarts - (glee | volleyball | math | art)
only_art = art - (glee | volleyball | math | commarts)

# OUTPUT
print("All students in at least one club:", all_students)

print("Students in both Glee and Volleyball:", glee_and_volleyball)

print("\nONLY Glee:", only_glee)
print("ONLY Volleyball:", only_volleyball)
print("ONLY Math:", only_math)
print("ONLY CommArts:", only_commarts)
print("ONLY Art:", only_art)

glee_math_symdiff = glee ^ math
print("\nSymmetric Difference (Glee ^ Math):", glee_math_symdiff)

print("\nIs Glee a subset of all students?", glee <= all_students)
print("Is All students a superset of Glee?", all_students >= glee)

print("Is Glee a proper subset of all students?", glee < all_students)
print("Is All students a proper superset of Glee?", all_students > glee)
