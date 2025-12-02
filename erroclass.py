def errorclass():
    try:

        num=int(input("Enter a number: "))
        num *=10
        print(num)
        return num
    


    except ValueError:   
         print("You enter a non-numeric value. Enter a number please.")

    except KeyError:
        print("The key you entered does not exist")

    except:
   
      print("something went wrong")
    finally:
        print("Exiting program...")  
errorclass()        