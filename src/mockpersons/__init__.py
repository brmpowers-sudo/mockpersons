"""mockpersons — generate realistic mock person data for testing and development.

Quick start::

    from mockpersons import generate_person, generate_people

    person = generate_person()
    print(person.full_name)

    people = generate_people(10)
    for p in people:
        print(p.to_dict())

Public API:
    :class:`Person`          — dataclass representing a single mock person
    :func:`generate_person`  — generate one random Person
    :func:`generate_people`  — generate a list of n random Persons
    :func:`dataset_size`     — return the number of records in the dataset
"""

from mockpersons._generator import Person, dataset_size, generate_people, generate_person

__all__ = ["Person", "generate_person", "generate_people", "dataset_size"]
__version__ = "0.1.0"
