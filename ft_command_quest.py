import sys
def main()->None:
    argumnts=sys.argv[1:]
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(argumnts)==0:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(argumnts)}")
    i=1
    for arg in argumnts:
        print(f"Argument {i}: {arg}")
        i +=1
    print(f"Total arguments: {i}")
if __name__=="__main__":
    main()