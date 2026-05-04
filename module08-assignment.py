
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cloud Strategy": 200,
    "Cybersecurity": 225,
    "IT Support": 90
}

customer1 = {"company_name": "TechNova", "contact_person": "Alice Ward", "email": "alice@technova.com", "phone": "555-0101"}
customer2 = {"company_name": "GreenGrid", "contact_person": "Bob Miller", "email": "bob@greengrid.org", "phone": "555-0202"}
customer3 = {"company_name": "BlueSky Inc", "contact_person": "Charlie Day", "email": "charlie@bluesky.com", "phone": "555-0303"}
customer4 = {"company_name": "Solaris", "contact_person": "Diana Prince", "email": "diana@solaris.io", "phone": "555-0404"}

customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

print("\nAll Customers:")
print("-" * 60)
for cid, info in customers.items():
    print(f"ID: {cid} | Company: {info['company_name']} | Contact: {info['contact_person']}")

print("\n\nCustomer Lookups:")
print("-" * 60)
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")

print(f"C002 Info: {c002_info}")
print(f"C003 Contact: {c003_contact}")
print(f"C999 Lookup: {c999_info}")

print("\n\nUpdating Customer Information:")
print("-" * 60)
customers["C001"]["phone"] = "555-9999"
customers["C002"]["industry"] = "Renewable Energy"
print(f"Updated C001 Phone: {customers['C001']['phone']}")
print(f"Updated C002 Industry: {customers['C002']['industry']}")

projects = {
    "C001": [
        {"name": "E-Commerce Portal", "service": "Web Development", "hours": 40, "budget": 6000, "status": "completed"},
        {"name": "Data Migration", "service": "Data Analysis", "hours": 20, "budget": 3500, "status": "active"}
    ],
    "C002": [
        {"name": "Cloud Setup", "service": "Cloud Strategy", "hours": 50, "budget": 10000, "status": "active"}
    ],
    "C003": [
        {"name": "Security Audit", "service": "Cybersecurity", "hours": 30, "budget": 6750, "status": "pending"}
    ],
    "C004": [] 
}

print("\n\nProject Cost Calculations:")
print("-" * 60)
for cid, proj_list in projects.items():
    for proj in proj_list:
        rate = services.get(proj["service"], 0)
        cost = rate * proj["hours"]
        print(f"Project: {proj['name']} | Calculated Cost: ${cost}")

print("\n\nCustomer Statistics:")
print("-" * 60)
print(f"Customer IDs: {list(customers.keys())}")
print(f"Company Names: {[c['company_name'] for c in customers.values()]}")
print(f"Total Customers: {len(customers)}")

print("\n\nService Usage Analysis:")
print("-" * 60)
service_counts = {}
for proj_list in projects.values():
    for proj in proj_list:
        service = proj["service"]
        service_counts[service] = service_counts.get(service, 0) + 1
print(f"Usage counts: {service_counts}")

print("\n\nFinancial Summary:")
print("-" * 60)
all_projs = [p for sublist in projects.values() for p in sublist]
total_hours = sum(p["hours"] for p in all_projs)
total_budget = sum(p["budget"] for p in all_projs)
avg_budget = total_budget / len(all_projs) if all_projs else 0
max_budget = max(p["budget"] for p in all_projs) if all_projs else 0
min_budget = min(p["budget"] for p in all_projs) if all_projs else 0

print(f"Total Hours: {total_hours}")
print(f"Total Budget: ${total_budget}")
print(f"Average Budget: ${avg_budget:.2f}")
print(f"Max Budget: ${max_budget} | Min Budget: ${min_budget}")

print("\n\nCustomer Summary Report:")
print("-" * 60)
for cid, info in customers.items():
    cust_projs = projects.get(cid, [])
    p_count = len(cust_projs)
    p_hours = sum(p["hours"] for p in cust_projs)
    p_budget = sum(p["budget"] for p in cust_projs)
    print(f"{info['company_name']} ({cid}): Projects: {p_count}, Hours: {p_hours}, Total Budget: ${p_budget}")

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}
print(adjusted_rates)

print("\n\nActive Customers (with projects):")
print("-" * 60)
active_customers = {cid: info for cid, info in customers.items() if len(projects.get(cid, [])) > 0}
print(list(active_customers.keys()))

print("\n\nCustomer Budget Totals:")
print("-" * 60)
customer_budgets = {cid: sum(p["budget"] for p in projs) for cid, projs in projects.items()}
print(customer_budgets)

print("\n\nService Pricing Tiers:")
print("-" * 60)
service_tiers = {s: ("Premium" if r >= 200 else "Standard" if r >= 100 else "Basic") for s, r in services.items()}
print(service_tiers)

def validate_customer(customer_dict):
    required = ["company_name", "contact_person", "email", "phone"]
    return all(field in customer_dict for field in required)

print("\n\nCustomer Validation:")
print("-" * 60)
for cid, info in customers.items():
    print(f"Customer {cid} valid: {validate_customer(info)}")

print("\n\nProject Status Summary:")
print("-" * 60)
status_counts = {}
for proj_list in projects.values():
    for proj in proj_list:
        status = proj["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
print(status_counts)

def analyze_customer_budgets(projects_dict):
    stats = {}
    for cid, projs in projects_dict.items():
        if not projs:
            stats[cid] = {'total': 0, 'average': 0, 'count': 0}
            continue
        total = sum(p['budget'] for p in projs)
        stats[cid] = {
            'total': total,
            'average': total / len(projs),
            'count': len(projs)
        }
    return stats

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
print(analyze_customer_budgets(projects))

def recommend_services(customer_id, customers, projects, services):
    used_services = {p['service'] for p in projects.get(customer_id, [])}
    available_services = set(services.keys())
    recommendations = list(available_services - used_services)
    return recommendations

print("\n\nService Recommendations:")
print("-" * 60)
print(f"Recommendations for C001: {recommend_services('C001', customers, projects, services)}")