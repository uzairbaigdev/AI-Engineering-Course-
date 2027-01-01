"""Developer profile and skill evaluation using Python operators."""

developer_name = "Jordan Lee"
developer_age = 22
experience_years = 2
programming_skills = ["Python", "SQL", "Git"]

# Arithmetic operators: project experience two years into the future.
experience_after_two_years = experience_years + 2

# Assignment operators: update the current experience value.
experience_years += 1

# Comparison and logical operators.
is_adult = developer_age >= 18
is_eligible = developer_age >= 18 and experience_years > 0

# Identity operators check whether both names point to the same list object.
skills_alias = programming_skills
skills_copy = programming_skills.copy()
same_list_as_alias = programming_skills is skills_alias
same_list_as_copy = programming_skills is skills_copy

# Membership operator.
knows_python = "Python" in programming_skills

# Bitwise operators with two integer values.
first_number = 10  # 0b1010
second_number = 6   # 0b0110
bitwise_and = first_number & second_number
bitwise_or = first_number | second_number
bitwise_xor = first_number ^ second_number
bitwise_left_shift = first_number << 1
bitwise_right_shift = first_number >> 1

# Parentheses make the intended order of operations explicit.
calculated_score = (experience_years + 2) * 3 - (developer_age // 10)


