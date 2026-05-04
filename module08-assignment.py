# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Service categories and hourly rates
#we need to create a dictionary containing all the services as well as their rates per hour
#each amount is in dollars
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cloud Infrastructure": 400,
    "Cybersecurity Audit": 200,
    "Mobile App Development": 260,
    "IT Consulting": 90,
    "Machine Learning": 230,
}

# TODO 2: Individual customer dictionaries
#we must create each customer general information like their names, companies, and phone numbers, as well as their email
customer1 = {
    "company_name":   "SALGIO Inc.",
    "contact_person": "Eloy Dellan",
    "email":          "edellan@salgio.com",
    "phone":          "813-943-5878",
}

customer2 = {
    "company_name":   "Geointer Analytics",
    "contact_person": "Samuel Garcia",
    "email":          "sgarcia@geointera.com",
    "phone":          "786-332-7770",
}

customer3 = {
    "company_name":   "Cometin SA",
    "contact_person": "Gian Ciarcia",
    "email":          "gciarcia@cometin.com",
    "phone":          "786-763-8042",
}

customer4 = {
    "company_name":   "Bigot Systems",
    "contact_person": "Aldo Pace",
    "email":          "apace@bigot.com",
    "phone":          "813-454-5121",
}

customer5 = {
    "company_name":   "SUB21 Tech",
    "contact_person": "Joseph Mahagin",
    "email":          "jmahagin@sub21.com",
    "phone":          "813-905-6060",
}

# TODO 3: Master customers dictionary (nested)
#we assign a variable to each customer, to type less when trying to find one
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4,
    "C005": customer5,
}

# TODO 4: Display all customers
#now, we print all of our customers info
print("\nAll Customers:")
print("-" * 60)
for cid, info in customers.items():
    print(f"  ID : {cid}")
    print(f"  Company : {info['company_name']}")
    print(f"  Contact : {info['contact_person']}")
    print(f"  Email   : {info['email']}")
    print(f"  Phone   : {info['phone']}")
    print()

# TODO 5: Customer lookups
print("\nCustomer Lookups:")
print("-" * 60)

# Direct dictionary access for C002
#we look inside the dictionary we created for the customer n2 info
c002_info = customers["C002"]
print("C002 Full Info:")
for key, val in c002_info.items():
    print(f"  {key}: {val}")

# Access nested value for C003 contact person
#we look inside the nested value, which is only the name of the person, inside the dictionary
c003_contact = customers["C003"]["contact_person"]
print(f"\nC003 Contact Person: {c003_contact}")

# Safe lookup for a non-existent customer using .get()
#we display a "not found" message because we dont have a 999th customer, we only have 5 
c999_info = customers.get("C999", "Customer not found")
print(f"\nC999 Lookup Result: {c999_info}")

# TODO 6: Update customer information
print("\n\nUpdating Customer Information:")
print("-" * 60)

# Update C001 phone number
#we write a new phone integer, which will replace our old phone number 
customers["C001"]["phone"] = "786-161-9089"
print(f"C001 updated phone: {customers['C001']['phone']}")

# Add 'industry' field to C002
customers["C002"]["industry"] = "Business Intelligence"
print(f"C002 new industry field: {customers['C002']['industry']}")

# Confirm updates
print("\nUpdated C001 record:")
for key, val in customers["C001"].items():
    print(f"  {key}: {val}")

print("\nUpdated C002 record:")
for key, val in customers["C002"].items():
    print(f"  {key}: {val}")

# TODO 7: Project data structure
projects = {
    "C001": [
        {"name": "E-Commerce Redesign",   "service": "Web Development",        "hours": 120, "budget": 18000, "status": "completed"},
        {"name": "Sales Dashboard",        "service": "Data Analysis",           "hours":  60, "budget": 10500, "status": "active"},
    ],
    "C002": [
        {"name": "Data Warehouse Build",   "service": "Cloud Infrastructure",   "hours":  80, "budget": 16000, "status": "active"},
        {"name": "Fraud Detection Model",  "service": "Machine Learning",       "hours":  50, "budget": 12500, "status": "pending"},
    ],
    "C003": [
        {"name": "Fleet Tracker App",      "service": "Mobile App Development", "hours": 100, "budget": 16000, "status": "active"},
        {"name": "Security Assessment",    "service": "Cybersecurity Audit",    "hours":  40, "budget":  9000, "status": "completed"},
    ],
    "C004": [
        {"name": "Network Overhaul",       "service": "IT Consulting",          "hours":  70, "budget":  6650, "status": "completed"},
    ],
    "C005": [
        {"name": "AI Chatbot Integration", "service": "Machine Learning",       "hours":  90, "budget": 22500, "status": "active"},
        {"name": "Corporate Website",      "service": "Web Development",        "hours":  55, "budget":  8250, "status": "pending"},
    ],
}

print("\n\nProject Information:")
print("-" * 60)
for cid, proj_list in projects.items():
    company = customers[cid]["company_name"]
    print(f"\n{cid} – {company}")
    for proj in proj_list:
        print(f"  Project : {proj['name']}")
        print(f"    Service : {proj['service']}")
        print(f"    Hours   : {proj['hours']}")
        print(f"    Budget  : ${proj['budget']:,.2f}")
        print(f"    Status  : {proj['status']}")

# TODO 8: Calculate project costs using service rates
#we create a loop that multiplies the rate times the hours
print("\n\nProject Cost Calculations:")
print("-" * 60)
for cid, proj_list in projects.items():
    company = customers[cid]["company_name"]
    print(f"\n{cid} – {company}")
    for proj in proj_list:
        rate = services[proj["service"]]
        cost = rate * proj["hours"]
        print(f"  {proj['name']}")
        print(f"    Rate: ${rate}/hr  |  Hours: {proj['hours']}  |  Calculated Cost: ${cost:,.2f}")

# TODO 9: Customer statistics using dictionary methods
print("\n\nCustomer Statistics:")
print("-" * 60)

# All customer IDs using .keys()
customer_ids = list(customers.keys())
print(f"Customer IDs: {customer_ids}")

# All company names using .values()
company_names = [info["company_name"] for info in customers.values()]
print(f"Companies   : {company_names}")

# Total customer count using len()
print(f"Total Customers: {len(customers)}")

# TODO 10: Service usage analysis
print("\n\nService Usage Analysis:")
print("-" * 60)

service_counts = {}
for proj_list in projects.values():
    for proj in proj_list:
        svc = proj["service"]
        service_counts[svc] = service_counts.get(svc, 0) + 1

for svc, count in service_counts.items():
    print(f"  {svc}: {count} project(s)")

# TODO 11: Financial aggregations
print("\n\nFinancial Summary:")
print("-" * 60)

all_projects = [proj for proj_list in projects.values() for proj in proj_list]

total_hours  = sum(proj["hours"]  for proj in all_projects)
total_budget = sum(proj["budget"] for proj in all_projects)
avg_budget   = total_budget / len(all_projects)
max_budget   = max(proj["budget"] for proj in all_projects)
min_budget   = min(proj["budget"] for proj in all_projects)
#this are thr calculations we must do and then print them for each project, rounded to two decimals 
print(f"  Total Hours           : {total_hours}")
print(f"  Total Budget          : ${total_budget:,.2f}")
print(f"  Average Project Budget: ${avg_budget:,.2f}")
print(f"  Most Expensive Project: ${max_budget:,.2f}")
print(f"  Least Expensive Project: ${min_budget:,.2f}")

# TODO 12: Customer summary report
print("\n\nCustomer Summary Report:")
print("-" * 60)

for cid, info in customers.items():
    proj_list = projects.get(cid, [])
    num_projects = len(proj_list)
    cust_hours   = sum(p["hours"]  for p in proj_list)
    cust_budget  = sum(p["budget"] for p in proj_list)

    print(f"\n{cid} | {info['company_name']}")
    print(f"  Contact  : {info['contact_person']} ({info['email']})")
    print(f"  Projects : {num_projects}")
    print(f"  Hours    : {cust_hours}")
    print(f"  Budget   : ${cust_budget:,.2f}")
    
# TODO 13: Rate adjustments using dictionary comprehension (10% increase)
print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)

adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

for svc, rate in adjusted_rates.items():
    print(f"  {svc}: ${rate:.2f}/hr")

# TODO 14: Filter active customers using dictionary comprehension
print("\n\nActive Customers (with projects):")
print("-" * 60)

active_customers = {cid: info for cid, info in customers.items() if cid in projects}

for cid, info in active_customers.items():
    print(f"  {cid}: {info['company_name']}")

# TODO 15: Project summaries – total budget per customer (dict comprehension)
print("\n\nCustomer Budget Totals:")
print("-" * 60)

customer_budgets = {
    cid: sum(p["budget"] for p in proj_list)
    for cid, proj_list in projects.items()
}

for cid, total in customer_budgets.items():
    print(f"  {cid} ({customers[cid]['company_name']}): ${total:,.2f}")

# TODO 16: Service pricing tiers using dictionary comprehension
print("\n\nService Pricing Tiers:")
print("-" * 60)

service_tiers = {
    svc: ("Premium" if rate >= 200 else ("Standard" if rate >= 100 else "Basic"))
    for svc, rate in services.items()
}

for svc, tier in service_tiers.items():
    print(f"  {svc} (${services[svc]}/hr): {tier}")

# TODO 17: Customer validation function
print("\n\nCustomer Validation:")
print("-" * 60)

def validate_customer(customer_dict):
    """Return True if all required fields are present and non-empty."""
    required_fields = ["company_name", "contact_person", "email", "phone"]
    for field in required_fields:
        if field not in customer_dict or not customer_dict[field]:
            return False
    return True

for cid, info in customers.items():
    is_valid = validate_customer(info)
    status   = "Valid " if is_valid else "Invalid "
    print(f"  {cid} ({info['company_name']}): {status}")

# TODO 18: Project status tracking with loops and conditionals
print("\n\nProject Status Summary:")
print("-" * 60)

status_counts = {}
for proj_list in projects.values():
    for proj in proj_list:
        s = proj["status"]
        status_counts[s] = status_counts.get(s, 0) + 1

for status, count in status_counts.items():
    print(f"  {status.capitalize()}: {count} project(s)")

# TODO 19: Budget analysis function with aggregation
print("\n\nDetailed Budget Analysis:")
print("-" * 60)

def analyze_customer_budgets(projects_dict):
    """
    Returns a dict mapping customer IDs to budget statistics.
    Each value is {'total': ..., 'average': ..., 'count': ...}.
    """
    analysis = {}
    for cid, proj_list in projects_dict.items():
        budgets = [p["budget"] for p in proj_list]
        count   = len(budgets)
        total   = sum(budgets)
        average = total / count if count > 0 else 0
        analysis[cid] = {"total": total, "average": average, "count": count}
    return analysis

budget_analysis = analyze_customer_budgets(projects)

for cid, stats in budget_analysis.items():
    company = customers[cid]["company_name"]
    print(f"\n  {cid} – {company}")
    print(f"    Projects : {stats['count']}")
    print(f"    Total    : ${stats['total']:,.2f}")
    print(f"    Average  : ${stats['average']:,.2f}")

# TODO 20: Service recommendation system
print("\n\nService Recommendations:")
print("-" * 60)

def recommend_services(customer_id, customers_dict, projects_dict, services_dict):
    """
    Recommends services the customer hasn't used yet, filtered by
    whether their average project budget can cover at least 20 hours
    of that service.
    """
    proj_list = projects_dict.get(customer_id, [])

    # Determine already-used services
    used_services = {p["service"] for p in proj_list}

    # Estimate budget capacity: average project budget for this customer
    if proj_list:
        avg_proj_budget = sum(p["budget"] for p in proj_list) / len(proj_list)
    else:
        avg_proj_budget = 0

    recommendations = []
    for svc, rate in services_dict.items():
        if svc not in used_services:
            # Recommend if customer could afford at least 20 hours
            if avg_proj_budget >= rate * 20:
                recommendations.append(svc)

    return recommendations

for cid in customers:
    recs = recommend_services(cid, customers, projects, services)
    company = customers[cid]["company_name"]
    if recs:
        print(f"\n  {cid} – {company} recommendations:")
        for svc in recs:
            print(f"    • {svc} (${services[svc]}/hr)")
    else:
        print(f"\n  {cid} – {company}: No new recommendations at this time.")

print("\n" + "=" * 60)
print("END OF REPORT")
print("=" * 60)