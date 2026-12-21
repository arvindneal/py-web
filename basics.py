from dataclasses import dataclass


# 1. DATA MODEL: Defines what our data looks like
@dataclass
class Student:
    name: str
    scores: list[int]


# 2. CORE LOGIC: Pure functions that do one specific job
def calculate_average(scores: list[int]) -> float:
    """Returns the average of a list of numbers."""
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


def is_passing(average: float, passing_grade: float = 70.0) -> bool:
    """Checks if an average meets the passing threshold."""
    return average >= passing_grade


# 3. ENTRY POINT: Orchestrates the workflow and handles input/output
def main() -> None:
    students = [
        Student(name="Alice", scores=[85, 90, 92]),
        Student(name="Bob", scores=[60, 65, 58]),
    ]

    for student in students:
        avg = calculate_average(student.scores)
        status = "PASS" if is_passing(avg) else "FAIL"
        print(f"{student.name}: Average = {avg:.1f} ({status})")


# 4. EXECUTION GUARD: Ensures main() only runs when executed directly
if __name__ == "__main__":
    main()