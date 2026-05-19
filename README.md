# mockpersons

Generate realistic mock person data for testing and development. No network calls, no external dependencies — data ships with the package.

```python
from mockpersons import generate_person, generate_people

person = generate_person()
print(person.full_name)   # "Floyd Philliskirk"
print(person.email)       # "fphilliskirk3@ted.com"
```

## Installation

```bash
pip install mockpersons
```

Requires Python 3.8+.

## Quick start

```python
from mockpersons import generate_person, generate_people

# One person
p = generate_person()
print(p.first_name, p.last_name, p.email, p.ip_address)

# Many people
people = generate_people(100)
emails = [p.email for p in people]

# Reproducible output — same seed → same result
p = generate_person(seed=42)

# As a plain dict (for JSON, databases, etc.)
record = p.to_dict()
# {"id": 7, "first_name": "Floyd", "last_name": "Philliskirk",
#  "email": "...", "gender": "Male", "ip_address": "...", "full_name": "Floyd Philliskirk"}
```

## API reference

### `generate_person(seed=None) → Person`

Returns a single randomly selected `Person`.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `seed` | `int \| None` | `None` | Random seed for reproducible output |

---

### `generate_people(n, seed=None) → list[Person]`

Returns a list of `n` randomly selected `Person` objects. Sampling is **with replacement**.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `n` | `int` | required | Number of persons to generate (must be ≥ 1) |
| `seed` | `int \| None` | `None` | Random seed for reproducible output |

Raises `ValueError` if `n < 1`.

---

### `dataset_size() → int`

Returns the total number of records in the bundled dataset (1 000).

---

### `Person`

A dataclass with the following fields:

| Field | Type | Example |
|-------|------|---------|
| `id` | `int` | `7` |
| `first_name` | `str` | `"Floyd"` |
| `last_name` | `str` | `"Philliskirk"` |
| `email` | `str` | `"fphilliskirk3@ted.com"` |
| `gender` | `str` | `"Male"` |
| `ip_address` | `str` | `"191.88.195.36"` |

**Properties:**

- `full_name` → `"{first_name} {last_name}"`

**Methods:**

- `to_dict()` → plain `dict` including all fields plus `full_name`

## Use cases

**Seeding a test database**
```python
from mockpersons import generate_people

def seed_users(db_session):
    for p in generate_people(50, seed=0):  # seed=0 for repeatable seeds
        db_session.add(User(name=p.full_name, email=p.email))
    db_session.commit()
```

**Generating fixture data for unit tests**
```python
from mockpersons import generate_person

def test_welcome_email():
    user = generate_person(seed=1)
    result = format_welcome_email(user.first_name, user.email)
    assert user.first_name in result
```

**Building a mock API response**
```python
from mockpersons import generate_people
import json

people = [p.to_dict() for p in generate_people(10)]
print(json.dumps(people, indent=2))
```

## Dataset

The bundled dataset contains 1 000 records with realistic-looking (but entirely fictional) names, email addresses, genders, and IPv4 addresses. All data is synthetic — no real persons are represented.

## License

MIT
