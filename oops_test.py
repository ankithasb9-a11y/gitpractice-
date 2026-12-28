class parent:
    def parent_method(self):
        print("this is the parent class")
class child(parent):
    def child_method(self):
        print("this is the child class")
class grandchild(child):
    def grandchild_method(self):
        print("this is the grandchild class")
obj = grandchild()
print(issubclass(child,parent))
print(issubclass(grandchild,child))
print(issubclass(grandchild,parent))
print(isinstance(obj,grandchild))
print(isinstance(obj,child))
print(isinstance(obj,parent))        
                    