import pytest

from datastore import DataStore


@pytest.fixture()
def ds():
    return DataStore()


def test_create_and_get_all(ds):
    assert ds.get_all() == []
    a = ds.create('Foo')
    b = ds.create('Bar')
    all_items = ds.get_all()
    assert len(all_items) == 2
    assert a in all_items and b in all_items


def test_create_requires_name(ds):
    with pytest.raises(ValueError):
        ds.create('')


def test_update_existing(ds):
    item = ds.create('Original')
    item_id = item['id']
    updated = ds.update(item_id, 'NewName')
    assert updated['name'] == 'NewName'


def test_update_nonexistent_raises(ds):
    with pytest.raises(KeyError):
        ds.update(9999, 'name')


def test_delete_existing_and_nonexistent(ds):
    item = ds.create('ToDelete')
    item_id = item['id']
    ds.delete(item_id)
    assert all(i['id'] != item_id for i in ds.get_all())
    with pytest.raises(KeyError):
        ds.delete(item_id)


def test_search_empty_returns_all(ds):
    item1 = ds.create('Milk')
    item2 = ds.create('Bread')
    assert ds.search('') == [item1, item2]
    assert ds.search(None) == [item1, item2]


def test_search_matches_case_insensitive_substring(ds):
    ds.create('Almond milk')
    ds.create('Chocolate')
    results = ds.search('milk')
    assert len(results) == 1
    assert results[0]['name'] == 'Almond milk'


def test_search_no_matches_returns_empty(ds):
    ds.create('Apple')
    assert ds.search('banana') == []
