import math

def calculate_attendance(attended_classes: int, total_classes: int) -> dict:
    """
    Calculate a student's attendance percentage.

    Args:
        attended_classes: Number of classes attended.
        total_classes: Total number of classes conducted.

    Returns:
        A dictionary containing the attendance percentage.
    """

    if total_classes <= 0:
        return {"error": "Total classes must be greater than zero."}

    if attended_classes < 0 or attended_classes > total_classes:
        return {"error": "Invalid attendance details."}

    percentage = (attended_classes / total_classes) * 100

    return {
        "attended_classes": attended_classes,
        "total_classes": total_classes,
        "attendance_percentage": round(percentage, 2)
    }



import math


def calculate_required_classes(
    attended_classes: int,
    total_classes: int,
    planned_total_classes: int,
    target_percentage: float
) -> dict:
    """Check whether a student can reach their target in a fixed schedule."""

    if total_classes <= 0 or planned_total_classes < total_classes:
        return {"error": "Invalid class schedule."}

    if attended_classes < 0 or attended_classes > total_classes:
        return {"error": "Invalid attendance details."}

    if not 0 < target_percentage <= 100:
        return {"error": "Target percentage must be above 0 and at most 100."}

    remaining_classes = planned_total_classes - total_classes

    required_final_attendance = math.ceil(
        planned_total_classes * target_percentage / 100
    )

    classes_needed = max(0, required_final_attendance - attended_classes)

    achievable = classes_needed <= remaining_classes

    maximum_attendance = (
        (attended_classes + remaining_classes) / planned_total_classes
    ) * 100

    return {
        "remaining_classes": remaining_classes,
        "classes_needed_to_attend": classes_needed,
        "can_reach_target": achievable,
        "maximum_possible_percentage": round(maximum_attendance, 2)
    }


def calculate_medical_adjusted_attendance(
    attended_classes: int,
    total_classes: int,
    approved_medical_classes: int
) -> dict:
    """Exclude approved medical classes from the attendance denominator."""

    if total_classes <= 0:
        return {"error": "Total classes must be greater than zero."}

    if attended_classes < 0 or attended_classes > total_classes:
        return {"error": "Invalid attendance details."}

    if approved_medical_classes < 0 or approved_medical_classes > total_classes:
        return {"error": "Invalid medical leave details."}

    adjusted_total = total_classes - approved_medical_classes

    if adjusted_total < attended_classes or adjusted_total == 0:
        return {"error": "Medical adjustment produces an invalid denominator."}

    percentage = (attended_classes / adjusted_total) * 100

    return {
        "actual_percentage": round(attended_classes / total_classes * 100, 2),
        "adjusted_total_classes": adjusted_total,
        "medical_adjusted_percentage": round(percentage, 2)
    }
