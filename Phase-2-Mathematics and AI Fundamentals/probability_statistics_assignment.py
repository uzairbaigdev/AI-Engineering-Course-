"""Calculate student score statistics and email classification probabilities."""

from collections import Counter

import numpy as np


student_scores = [72, 85, 90, 85, 68, 94, 78, 85, 91, 76]

email_records = [
    {"id": 1, "classification": "spam", "suspicious_link": True},
    {"id": 2, "classification": "not spam", "suspicious_link": False},
    {"id": 3, "classification": "spam", "suspicious_link": True},
    {"id": 4, "classification": "not spam", "suspicious_link": False},
    {"id": 5, "classification": "spam", "suspicious_link": False},
    {"id": 6, "classification": "not spam", "suspicious_link": True},
    {"id": 7, "classification": "not spam", "suspicious_link": False},
    {"id": 8, "classification": "spam", "suspicious_link": True},
    {"id": 9, "classification": "not spam", "suspicious_link": False},
    {"id": 10, "classification": "spam", "suspicious_link": True},
    {"id": 11, "classification": "not spam", "suspicious_link": True},
    {"id": 12, "classification": "not spam", "suspicious_link": False},
]


def calculate_statistics(scores):
    """Return mean, median, mode, population variance, and std deviation."""
    if not scores:
        raise ValueError("At least one exam score is required.")

    score_counts = Counter(scores)
    highest_frequency = max(score_counts.values())
    modes = sorted(
        score for score, frequency in score_counts.items()
        if frequency == highest_frequency
    )

    return {
        "mean": float(np.mean(scores)),
        "median": float(np.median(scores)),
        "mode": modes,
        "variance": float(np.var(scores)),
        "standard_deviation": float(np.std(scores)),
    }


def calculate_email_probabilities(emails):
    """Return class counts, class probabilities, and P(spam | suspicious link)."""
    if not emails:
        raise ValueError("At least one email record is required.")

    classifications = Counter(email["classification"] for email in emails)
    total_emails = len(emails)
    spam_count = classifications["spam"]
    non_spam_count = classifications["not spam"]

    suspicious_link_emails = [email for email in emails if email["suspicious_link"]]
    spam_with_suspicious_link = sum(
        email["classification"] == "spam" for email in suspicious_link_emails
    )
    conditional_probability = (
        spam_with_suspicious_link / len(suspicious_link_emails)
        if suspicious_link_emails
        else None
    )

    return {
        "total_emails": total_emails,
        "spam_count": spam_count,
        "non_spam_count": non_spam_count,
        "spam_probability": spam_count / total_emails,
        "non_spam_probability": non_spam_count / total_emails,
        "suspicious_link_count": len(suspicious_link_emails),
        "spam_with_suspicious_link": spam_with_suspicious_link,
        "spam_given_suspicious_link": conditional_probability,
    }


def display_results(statistics, probabilities):
    """Print all statistical and email probability results clearly."""
    print("Student Exam Score Statistics")
    print(f"Scores: {student_scores}")
    print(f"Mean: {statistics['mean']:.2f}")
    print(f"Median: {statistics['median']:.2f}")
    print(f"Mode: {statistics['mode']}")
    print(f"Population variance: {statistics['variance']:.2f}")
    print(f"Population standard deviation: {statistics['standard_deviation']:.2f}")

    print("\nEmail Classification Probabilities")
    print(f"Total emails: {probabilities['total_emails']}")
    print(f"Spam emails: {probabilities['spam_count']}")
    print(f"Non-spam emails: {probabilities['non_spam_count']}")
    print(f"P(spam): {probabilities['spam_probability']:.2%}")
    print(f"P(not spam): {probabilities['non_spam_probability']:.2%}")

    print("\nConditional Probability")
    if probabilities["spam_given_suspicious_link"] is None:
        print("P(spam | suspicious link): undefined (no emails contain a suspicious link).")
    else:
        print(
            "P(spam | suspicious link): "
            f"{probabilities['spam_given_suspicious_link']:.2%} "
            f"({probabilities['spam_with_suspicious_link']} of "
            f"{probabilities['suspicious_link_count']} suspicious-link emails)"
        )


statistics_results = calculate_statistics(student_scores)
email_probability_results = calculate_email_probabilities(email_records)
display_results(statistics_results, email_probability_results)
