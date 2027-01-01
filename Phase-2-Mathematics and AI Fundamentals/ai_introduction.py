"""A simple AI application information system."""

application_name = "ChatGPT"
industry = "Technology and education"
purpose = "Answer questions, explain concepts, and help users create and analyze content."
uses_ai = True
ai_type = "Narrow AI"

print("AI Application Information")
print(f"Application: {application_name}")
print(f"Industry: {industry}")
print(f"Purpose: {purpose}")
print(f"Uses AI: {'Yes' if uses_ai else 'No'}")
print(f"AI type: {ai_type}")

if ai_type in ("Narrow AI", "AGI", "ASI"):
    if ai_type == "Narrow AI":
        print("Classification: This represents existing AI technology.")
    else:
        print("Classification: This represents a hypothetical AI capability.")
else:
    print("Classification: Unknown AI type; choose Narrow AI, AGI, or ASI.")
