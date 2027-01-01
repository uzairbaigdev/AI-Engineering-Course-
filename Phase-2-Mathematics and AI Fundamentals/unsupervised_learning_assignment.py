"""Group customers by monthly spending and summarize the groups."""

customers = [
    {"name": "Ava", "monthly_spending": 85.50},
    {"name": "Noah", "monthly_spending": 240.00},
    {"name": "Mia", "monthly_spending": 610.25},
    {"name": "Liam", "monthly_spending": 125.75},
    {"name": "Sophia", "monthly_spending": 420.00},
    {"name": "Ethan", "monthly_spending": 780.40},
    {"name": "Isabella", "monthly_spending": 55.00},
    {"name": "Lucas", "monthly_spending": 315.20},
]


def spending_group(monthly_spending):
    """Return a customer group based on monthly spending."""
    if monthly_spending < 200:
        return "Low Spending"
    if monthly_spending < 500:
        return "Medium Spending"
    return "High Spending"


def display_customer_groups(customer_list):
    """Display each customer's group and totals for all groups."""
    group_counts = {
        "Low Spending": 0,
        "Medium Spending": 0,
        "High Spending": 0,
    }

    print("Customer Spending Groups")
    for customer in customer_list:
        group = spending_group(customer["monthly_spending"])
        group_counts[group] += 1
        print(
            f"{customer['name']}: ${customer['monthly_spending']:.2f} per month "
            f"- {group}"
        )

    print("\nCustomer totals by group:")
    for group, count in group_counts.items():
        print(f"{group}: {count}")


display_customer_groups(customers)
