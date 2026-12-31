# ===== P1_rectangle =====
print("\n--- P1_rectangle ---")
length = float(input("Enter length: "))
width = float(input("Enter width: "))
area = length * width
perimeter = 2 * (length + width)
print("Area =", area)
print("Perimeter =", perimeter)

# ===== P2_age_in_days =====
print("\n--- P2_age_in_days ---")
age = int(input("Enter age: "))
months = age * 12
days = age * 365
print("Months =", months)
print("Days =", days)

# ===== P3_currency =====
print("\n--- P3_currency ---")
usd = float(input("Enter USD: "))
rate = float(input("Enter rate: "))
iqd = usd * rate
print("Amount in IQD =", iqd)

# ===== P4_last_digit =====
print("\n--- P4_last_digit ---")
n = int(input("Enter number: "))
last = n % 10
number = n // 10
print("Last digit =", last)
print("Number without last digit =", number)

# ===== P5_exam_time =====
print("\n--- P5_exam_time ---")
minutes = int(input("Enter minutes: "))
hours = minutes // 60
remaining = minutes % 60
print(hours, "h", remaining, "min")

# ===== E1_temperature =====
print("\n--- E1_temperature ---")
c = float(input("Enter C: "))
f = (9 / 5) * c + 32
print("F =", f)

# ===== E3_pass_fail =====
print("\n--- E3_pass_fail ---")
mark = float(input("Enter mark: "))
if mark >= 50:
    print("Pass")
else:
    print("Fail")

# ===== E4_largest =====
print("\n--- E4_largest ---")
a = float(input("Enter A: "))
b = float(input("Enter B: "))
c = float(input("Enter C: "))
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
print("Largest =", largest)

