def main():
    try: 
        m=int(input("Enter a integer "))
        return

    except Exception as e:
        print(e)
        return

    finally:
        print("I am finally, i will run, return se farak nehi parta")

main()

##finally always run , always.. breaks all rule