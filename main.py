
total_bill = float(input("Enter total bill amount: "))

amount_paid = float(input("Enter amount paid: "))

due_amount = total_bill - amount_paid
if due_amount > 0:
    print("Customer still owes:", due_amount)
elif due_amount == 0:
    print("Payment complete. No due amount.")
else:
    print("Extra payment received. Change to return:", due_amount)
