from dataclasses import dataclass
@dataclass
class TestCase:
    test_id:int
    test_title:str
    expected:str
    actual:str
    status:str

test_cases=[
    TestCase(111,"verify login","success","success","passed"),
    TestCase(112,"verify login button","success","not working","failed")
]

for test in test_cases:
    print(test)