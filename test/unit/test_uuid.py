'''
Tests that ensure UUIDs are generated correctly.
'''
# CV Heap
import unique_id


def test_string_seed():
    '''
    Check that random values from a string seed return correct values.
    '''
    unique_id.seed('some_seed')
    assert unique_id.new(4) == '77CX'
    assert unique_id.new(7) == 'eQC5fl7'
    assert unique_id.new(7) == 'jkqhjvE'


def test_integer_seed():
    '''
    Check that random values from an integer seed return correct values.
    '''
    unique_id.seed(12345)
    assert unique_id.new(4) == 'zaZs'
    assert unique_id.new(7) == 'wmJkhAI'
    assert unique_id.new(7) == 'kIw7f8z'


def test_int_vs_char_seed():
    '''
    Ensure string and character seeds produce different UUIDs.
    '''
    unique_id.seed(12345)
    integer_uuid = unique_id.new()
    unique_id.seed('12345')
    string_uuid = unique_id.new()
    assert integer_uuid != string_uuid
