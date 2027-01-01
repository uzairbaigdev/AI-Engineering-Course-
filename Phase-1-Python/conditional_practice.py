"""Developer job eligibility and performance evaluation system."""

developer_name = "Jordan Lee"
age = 22
experience_years = 3
has_python_skills = True
has_javascript_skills = True
has_degree = True

print("Developer Job Eligibility and Performance Evaluation")

# Truthy/falsy check: an empty name would be falsy.
if developer_name:
    name_provided = True
    print(f"Name provided: {developer_name}")
else:
    name_provided = False
    print("Name is required.")

# Check the minimum legal working age.
if age >= 18:
    print("Age requirement: met")
else:
    print("Age requirement: not met")

# Check the two-year experience threshold.
if experience_years >= 2:
    print("Experience requirement (2+ years): met")
else:
    print("Experience requirement (2+ years): not met")

# Assign a performance level from years of experience.
if experience_years >= 5:
    performance_level = "Senior Developer"
elif experience_years >= 3:
    performance_level = "Mid-Level Developer"
elif experience_years >= 1:
    performance_level = "Junior Developer"
else:
    performance_level = "Beginner"

# Nested conditions check required skills and degree.
if has_python_skills and has_javascript_skills:
    if has_degree:
        qualifications_met = True
        print("Skills and degree requirements: met")
    else:
        qualifications_met = False
        print("Skills are met, but a degree is required.")
else:
    qualifications_met = False
    if not has_python_skills or not has_javascript_skills:
        print("Both Python and JavaScript skills are required.")

# Use and, or, and not to evaluate eligibility and report missing qualifications.
age_and_experience_met = age >= 18 and experience_years >= 2
eligible = name_provided and age_and_experience_met and qualifications_met

# Ternary expression for a concise eligibility label.
eligibility_label = "Eligible" if eligible else "Not eligible"

print(f"Performance level: {performance_level}")
print(f"Job eligibility: {eligibility_label}")
