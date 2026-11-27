from attendance_tools import calculate_attendance

print("Test 1:", calculate_attendance(72, 90))

print("Test 2:", calculate_attendance(100, 90))

print("Test 3:", calculate_attendance(50, 0))

print("Test 4:", calculate_attendance(-5, 90))


from attendance_tools import (
    calculate_required_classes,
    calculate_medical_adjusted_attendance
)

print(
    "Test 5:",
    calculate_required_classes(60, 90, 120, 75)
)

print(
    "Test 6:",
    calculate_required_classes(60, 90, 120, 80)
)

print(
    "Test 7:",
    calculate_medical_adjusted_attendance(75, 120, 15)
)