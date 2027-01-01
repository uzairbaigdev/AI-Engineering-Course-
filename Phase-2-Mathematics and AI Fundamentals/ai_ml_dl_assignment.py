"""A short introduction to AI, machine learning, and deep learning."""

ai_name = "Artificial Intelligence (AI)"
ml_name = "Machine Learning (ML)"
dl_name = "Deep Learning (DL)"

ai_explanation = "The broad field of building systems that perform tasks requiring human-like intelligence."
ml_explanation = "A branch of AI where systems learn patterns from data to make predictions or decisions."
dl_explanation = "A branch of machine learning that uses multi-layer neural networks to learn complex patterns."
    
real_world_examples = {
    ai_name: "A rule-based chess program that selects legal moves and plans a strategy.",
    ml_name: "An email spam filter that learns to classify messages from labeled examples.",
    dl_name: "A speech recognition system that uses neural networks to turn spoken words into text.",
}

print("AI, Machine Learning, and Deep Learning")
print(f"{ai_name}: {ai_explanation}")
print(f"{ml_name}: {ml_explanation}")
print(f"{dl_name}: {dl_explanation}")

print("\nReal-world examples:")
for concept, example in real_world_examples.items():
    print(f"- {concept}: {example}")

print("\nRelationship: AI is the broad field. Machine learning is a subset of AI, and deep learning is a subset of machine learning.")
