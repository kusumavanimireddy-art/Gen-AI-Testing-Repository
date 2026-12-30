# class Tester:
#     def __init__(self,tester_id,tester_name):
#         self.tester_id=tester_id
#         self.tester_name=tester_name
#     def login(self):
#         print(f"tester {self.tester_name} (ID: {self.tester_id}) logged in")

# class manualtester(Tester):
#         def execute_manual_test(Self):
#             print("manual test is working")
# class automationtester(Tester):
#         def execute_automation_test(self):
#             print("automation test is working")

# manual=manualtester(1100,"kusuma")
# manual.login()
# manual.execute_manual_test()  

# automation=automationtester(2200,"devi")
# automation.login()
# automation.execute_automation_test()


###      OVERRIDING       #####
"""class Tester:
    def __init__(self,tester_id,tester_name):
        self.tester_id=tester_id
        self.tester_name=tester_name
    def login(self):
        print(f"tester {self.tester_name} (ID: {self.tester_id}) logged in")
    def run(self):
        print("testers are execution test cases")

class manualtester(Tester):
        def execute_manual_test(Self):
            print("manual test is working")
        def run(self):
             print("manual tester is testing some cases")    
class automationtester(Tester):
        def execute_automation_test(self):
            print("automation test is working")

manual=manualtester(1100,"kusuma")
manual.run()
manual.login()
manual.execute_manual_test() """ 

# activity-1
# create a class
# chatbot(response(), report), rag(response(), report()), agent(same as before), basetest(parent)
# attributes --test_id, tets_name, test_execution,test_status

class BaseTest():
    def __init__(self,test_id,test_name,test_execution,test_status):
        self.test_id=test_id
        self.test_name=test_name
        self.test_execution=test_execution
        self.test_status=test_status
class chatbot(BaseTest):
    def response(self):
        print("the chatbot is given some response")
    def report(self):
        print("this is the report")
class rag(BaseTest):
    def response(self):
        print("the rag is given some response")
    def report(self):
        print("this is the report") 
class agent(BaseTest):
    def response(self):
        print("the agent is given some response")
    def report(self):
        print("this is the report") 
chatbot=chatbot(11,"devi","not run","fail")
chatbot.response()
chatbot.report()                      
