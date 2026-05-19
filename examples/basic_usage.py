"""Runnable examples showing common mockpersons usage patterns."""
from mockpersons import dataset_size, generate_people, generate_person

# --- Single person ---
person = generate_person()
print("Single person:")
print(f"  Name:  {person.full_name}")
print(f"  Email: {person.email}")
print(f"  IP:    {person.ip_address}")

# --- Reproducible output (useful in tests) ---
same_every_time = generate_person(seed=42)
print(f"\nSeeded person: {same_every_time.full_name}")

# --- Batch generation ---
print("\nTeam of 5:")
for p in generate_people(5, seed=0):
    print(f"  {p.id:>4}  {p.full_name:<30} {p.email}")

# --- As plain dicts (e.g. to feed into a database or JSON response) ---
records = [p.to_dict() for p in generate_people(3)]
print(f"\nDict records: {records[0]}")

# --- Dataset info ---
print(f"\nDataset contains {dataset_size()} records")
