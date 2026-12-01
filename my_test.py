from max_even_squared import max_even_squared   #import the function to be tested

def test_regular_case():                                
    assert max_even_squared([1, 2, 3, 4]) == 16            

def test_no_even_numbers():
    try:
        max_even_squared([1, 3, 5])
        assert False, "Expected an exception but none was raised"
    except ValueError as e:
        assert "no even numbers found" in str(e)

# complete the following test methods
def test_not_a_list():
    try:
        max_even_squared("apple")
        assert False, "expected and exception but none was raised"      #if not False:    raise AssertionError("Expected an exception but none was raised")
    except TypeError as e:
        assert "not a list" in str(e)
    ### YOUR CODE HERE ###

def test_non_integer_in_list():
    try:
        max_even_squared([1,2, 'apple'])
        assert False, "expected and exception but none was raised"
    except TypeError as e:
        assert "only integers are allowed" in str(e)

    ### YOUR CODE HERE ###

def test_empty_list():
    try:
        max_even_squared([])
        assert False, "expected and exception but none was raised"
    except ValueError as e:
        assert "no even numbers found" in str(e)
    ### YOUR CODE HERE ###


#- return an error when a list without any even numbers, such as `[1, 3, 5]`, are passed into the function
#- return an error when when non-list objects, such as `'apple'`, are passed into the function
#- return an error when lists with non-integer values, such as `[1, 3, 'apple']` are passed into the function
#- return an error if an empty list is passed into the function



#max_even_squared([1, 3, 5])

#max_even_squared("apple")

#max_even_squared([1, 2, "apple"])

#max_even_squared([])