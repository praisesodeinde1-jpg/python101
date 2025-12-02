def mixargs(*args,**kwargs):
    print("Position Arguments".upper())
    for i in args:
        print(i)
    print("Key value Arguments".upper())
    for key, value in kwargs.items():
        print(f"{key}: {value}")    


mixargs("ball", "book","pen",name= "praise",height =12)        