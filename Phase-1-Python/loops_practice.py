"""Developer skills and performance analysis using Python loops."""

programming_skills = ["Python", "JavaScript", "SQL", "Git", "HTML", "CSS"]

print("Developer Skills and Performance Analysis")

# Display every skill with a for loop.
print("\nProgramming skills:")
for skill in programming_skills:
    print(f"- {skill}")

# Count from 1 to 5 with a while loop.
print("\nCount from 1 to 5:")
counter = 1
while counter <= 5:
    print(counter)
    counter += 1

# Print even numbers from 2 through 20 using range().
print("\nEven numbers from 2 to 20:")
for number in range(2, 21, 2):
    print(number, end=" ")
print()

# Stop searching as soon as the selected skill is found.
target_skill = "SQL"
print(f"\nSearching for {target_skill}:")
for skill in programming_skills:
    print(f"Checking {skill}")
    if skill == target_skill:
        print(f"Found {target_skill}!")
        break

# Skip the selected skill while displaying the others.
skill_to_skip = "Git"
print(f"\nSkills except {skill_to_skip}:")
for skill in programming_skills:
    if skill == skill_to_skip:
        continue
    print(f"- {skill}")

# pass is a placeholder for a condition to implement later.
print("\nOptional certification check:")
has_certification = False
if has_certification:
    pass  # Add certification-specific handling here later.
else:
    print("No certification listed.")

# Nested loops create a simple multiplication table.
print("\nMultiplication table (1 to 3):")
for row in range(1, 4):
    for column in range(1, 4):
        print(f"{row * column:2}", end=" ")
    print()

# enumerate() displays each skill with a zero-based index.
print("\nIndexed programming skills:")
for index, skill in enumerate(programming_skills):
    print(f"{index}: {skill}")

# Loop through a dictionary's key-value pairs.
developer_info = {
    "name": "Jordan Lee",
    "experience_years": 3,
    "performance_level": "Mid-Level Developer",
    "available_for_work": True,
}

print("\nDeveloper information:")
for key, value in developer_info.items():
    print(f"{key}: {value}")
