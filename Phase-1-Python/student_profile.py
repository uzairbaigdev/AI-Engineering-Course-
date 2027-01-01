"""A simple student profile using Python's basic data types."""

student_name = "Alex Morgan"
student_age = 20
student_gpa = 3.8
is_enrolled = True

programming_skills = ["Python", "SQL", "HTML", "CSS", "JavaScript"]

student_info = {
    "name": student_name,
    "age": student_age,
    "gpa": student_gpa,
    "enrolled": is_enrolled,
    "skills": programming_skills,
}

subjects = ("Computer Science", "Mathematics", "English")

# Sets keep unique values, so the repeated Python entry appears only once.
programming_languages = {"Python", "Java", "Python", "C++"}

credits_text = "24"
credits = int(credits_text)

print("Data types:")
print("student_name:", type(student_name))
print("student_age:", type(student_age))
print("student_gpa:", type(student_gpa))
print("is_enrolled:", type(is_enrolled))
print("programming_skills:", type(programming_skills))
print("student_info:", type(student_info))
print("subjects:", type(subjects))
print("programming_languages:", type(programming_languages))
print("credits:", type(credits))


