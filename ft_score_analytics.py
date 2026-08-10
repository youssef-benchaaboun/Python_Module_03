import sys
def main()->None:
    argumnts=sys.argv[1:]
    list_scores=[]
    print("=== Player Score Analytics ===")
    for arg in argumnts:
        try:
            list_scores.append(int(arg))
        except:
            print(f"Invalid parameter: {arg}")
    if len(list_scores)==0:
        print(f"No scores provided. Usage: python3 {sys.argv[0]} <score1> <score2> ...")
    else:
        print(f"Total players: {len(list_scores)}")
        print(f"Total score: {sum(list_scores)}")
        print(f"Average score:{sum(list_scores)/len(list_scores)}")
        print(f"High score: {max(list_scores)}")
        print(f"Low score: {min(list_scores)}")
        print(f"Score range: {max(list_scores) - min(list_scores)}")

if __name__=="__main__":
    main()