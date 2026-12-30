#rules:
# marks should be between 0-100
# negative marks are invalid
# marks greater than 100 are invalid


# create ur own class of Exceptioninherit parent class-Exception

class InvalidMarkError(Exception):
    pass

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarkError("marks should be between 1-100")
    print("valid marks")

#test
try:
  validate_marks(120)
except InvalidMarkError as e:
  print("something went wrong")
 #1,2,120,47
 #         