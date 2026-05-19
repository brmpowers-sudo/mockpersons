"""Core data loading and mock person generation logic."""
from __future__ import annotations

import csv
import pathlib
import random
from dataclasses import dataclass
from typing import List, Optional

_DATA_FILE = pathlib.Path(__file__).parent / "data" / "MOCK_DATA.csv"

_DATA: Optional[List[dict]] = None


def _get_data() -> List[dict]:
    global _DATA
    if _DATA is None:
        with _DATA_FILE.open(newline="", encoding="utf-8") as f:
            _DATA = list(csv.DictReader(f))
    return _DATA


@dataclass
class Person:
    """A mock person record.

    Attributes:
        id: Unique numeric identifier (1-based, from the source dataset).
        first_name: Given name.
        last_name: Family name.
        email: Email address.
        gender: Gender string as recorded in the dataset.
        ip_address: IPv4 address string.

    Properties:
        full_name: ``"{first_name} {last_name}"``
    """

    id: int
    first_name: str
    last_name: str
    email: str
    gender: str
    ip_address: str

    @property
    def full_name(self) -> str:
        """Return the person's full name as a single string."""
        return f"{self.first_name} {self.last_name}"

    def to_dict(self) -> dict:
        """Return all fields as a plain dictionary.

        Returns:
            dict with keys: id, first_name, last_name, email, gender,
            ip_address, full_name.
        """
        return {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "gender": self.gender,
            "ip_address": self.ip_address,
            "full_name": self.full_name,
        }


def _row_to_person(row: dict) -> Person:
    return Person(
        id=int(row["id"]),
        first_name=row["first_name"],
        last_name=row["last_name"],
        email=row["email"],
        gender=row["gender"],
        ip_address=row["ip_address"],
    )


def generate_person(seed: Optional[int] = None) -> Person:
    """Generate a single random mock person.

    Args:
        seed: Optional integer seed for reproducible output. Passing the same
            seed always returns the same person.

    Returns:
        A :class:`Person` instance with randomised data drawn from the
        bundled dataset of ~1 000 records.

    Example::

        from mockpersons import generate_person

        person = generate_person()
        print(person.full_name)   # e.g. "Floyd Philliskirk"
        print(person.email)       # e.g. "fphilliskirk3@ted.com"

        # Reproducible
        same_person = generate_person(seed=42)
    """
    rng = random.Random(seed)
    return _row_to_person(rng.choice(_get_data()))


def generate_people(n: int, seed: Optional[int] = None) -> List[Person]:
    """Generate a list of *n* random mock persons.

    Sampling is done **with replacement**, so duplicates are possible for
    large *n* values relative to the dataset size (~1 000 records).

    Args:
        n: Number of persons to generate. Must be a positive integer.
        seed: Optional integer seed for reproducible output.

    Returns:
        A list of :class:`Person` instances of length *n*.

    Raises:
        ValueError: If *n* is less than 1.

    Example::

        from mockpersons import generate_people

        people = generate_people(5)
        for p in people:
            print(p.full_name, p.email)

        # Reproducible batch
        team = generate_people(3, seed=0)
    """
    if n < 1:
        raise ValueError(f"n must be >= 1, got {n}")
    rng = random.Random(seed)
    return [_row_to_person(row) for row in rng.choices(_get_data(), k=n)]


def dataset_size() -> int:
    """Return the total number of records in the bundled dataset.

    Useful for understanding the upper bound on unique persons available.

    Returns:
        Integer count of records (typically 1 000).

    Example::

        from mockpersons import dataset_size
        print(dataset_size())  # 1000
    """
    return len(_get_data())
