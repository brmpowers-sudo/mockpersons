import pytest
from mockpersons import Person, dataset_size, generate_people, generate_person


def test_generate_person_returns_person():
    p = generate_person()
    assert isinstance(p, Person)


def test_person_fields_populated():
    p = generate_person()
    assert p.first_name
    assert p.last_name
    assert p.email
    assert p.ip_address
    assert isinstance(p.id, int)


def test_full_name():
    p = generate_person()
    assert p.full_name == f"{p.first_name} {p.last_name}"


def test_to_dict_keys():
    p = generate_person()
    d = p.to_dict()
    assert set(d) == {"id", "first_name", "last_name", "email", "gender", "ip_address", "full_name"}


def test_seed_reproducible():
    a = generate_person(seed=42)
    b = generate_person(seed=42)
    assert a == b


def test_different_seeds_differ():
    a = generate_person(seed=1)
    b = generate_person(seed=2)
    assert a != b


def test_generate_people_length():
    people = generate_people(7)
    assert len(people) == 7


def test_generate_people_all_persons():
    people = generate_people(3)
    assert all(isinstance(p, Person) for p in people)


def test_generate_people_seed_reproducible():
    a = generate_people(5, seed=0)
    b = generate_people(5, seed=0)
    assert a == b


def test_generate_people_invalid_n():
    with pytest.raises(ValueError):
        generate_people(0)


def test_dataset_size_positive():
    assert dataset_size() > 0
