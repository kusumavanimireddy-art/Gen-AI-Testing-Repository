class Bug:
    def __init__(self,bug_id,summary,severity):
        self.bug_id=bug_id
        self.summary=summary
        self.severity=severity
        self.status="open"
    def display(self):
        print(self.bug_id,"|",self.summary,"|",self.severity,"|",self.status)
    def close(self):
        self.status="closed"    
bugs=[]
for i in range(3):
        print("enter the details of the bugs:",i+1)
        bug_id=input("enter the bug id:")
        summary=input("enter the summary:")
        severity=input("enter the severity of bug:")
        bug=Bug(bug_id,summary,severity)
        bugs.append(bug)
print("All Bug Details:")
for bug in bugs:
        bug.display()
bugs[1].close()
print("after closing the second bug")
bugs[1].display()
