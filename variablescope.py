def scope_test():
    spam = "test spam"
    def do_local():
        spam = "local spam"
        print("spam inside do_local",spam)
        print("spam inside do_local",id(spam))

    def do_nonlocal():
        nonlocal spam
        spam = "nonlocal spam"
        print("spam inside do_nonlocal",spam)
        print("spam inside do_local",id(spam))

    def do_global():
        global spam
        spam = "global spam"
        print("spam inside do_global",spam)
        print("spam inside do_local",id(spam))

    
    do_local()
    print("After local assignment:", spam)
    print("after local assigment id",id(spam))
    do_nonlocal()
    print("After nonlocal assignment:", spam)
    print("After nonlocal assignment",id(spam))
    do_global()
    print("After global assignment:", spam)
    print("After global assignment",id(spam))

scope_test()
print("In global scope:", id(spam))
