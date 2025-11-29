import sys

if len(sys.argv) >= 5:
    student_name = sys.argv[1]
    branch = sys.argv[2]
    fees_paid = float(sys.argv[3])
    balance = float(sys.argv[4])
else:
    student_name = "khushi"
    branch = "BCA"
    fees_paid = 40000
    balance = 50000

print(f"Student name: {student_name}")
print(f"Branch: {branch}")
print(f"Fees paid: {fees_paid:.2f}")
print(f"Balance: {balance:.2f}")
