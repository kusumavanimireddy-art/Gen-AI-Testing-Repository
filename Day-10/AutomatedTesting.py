def test_division():
    try:
        result=10/0
    except ZeroDivisionError:
        print("test passed:division by zero")
    else:
        print("tets failed:exception not generated")
    finally:
        print("execution completed")        

    test_division()