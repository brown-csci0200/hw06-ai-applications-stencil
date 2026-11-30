from imp_hw6 import equal_encoding, merge_k
from classes import ListNode
from test_helpers import arr_to_listnode, listnode_to_arr

def test_example():
    assert 2 == 1 + 1


# Example for calling methods in imp_hw6.py
def test_example_equal_encoding():
    # Some examples from the handout (you should write tests with more!)
    assert equal_encoding("dad", "bob") == True
    assert equal_encoding("truth", "truce") == False


# Example for using linked list helpers (needed to test part 3)
def test_example_linked_list_helpers():

    # Make a linked list from a list
    single_linked_list = arr_to_listnode([1, 2, 3])

    # Example:  accessing components of the linked list
    # ListNode(1) -> ListNode(2) -> ListNode(3)
    assert 1 == single_linked_list.val
    assert 2 == single_linked_list.next.val
    assert 3 == single_linked_list.next.next.val

    # If needed for testing, can convert back to a list
    assert [1, 2, 3] == listnode_to_arr(single_linked_list)
    

# TODO:  Add more tests!
