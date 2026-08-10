import math
def get_player_pos() ->tuple:

    while True:
        finish=True
        data=input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            a,b,c=data.split(",")
        except:
            print("Invalid syntax")
            continue
        try:
            x=float(a)
        except ValueError as error:
            print(f"Error on parameter '{a}' :{error}")
            finish=False
        try:
            y=float(b)
        except ValueError as error:
            print(f"Error on parameter '{b}' :{error}")
            finish=False
        try:
            z=float(c)
        except ValueError as error:
            print(f"Error on parameter '{c}' :{error}")
            finish=False
        if finish:
            return (x,y,z)

def distance(point1:tuple,point2:tuple)->float:
    return math.sqrt((point1[0]-point2[0])**2 +(point1[1]-point2[1])**2 + (point1[2]-point2[2])**2)

def main()->None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    first_point=get_player_pos()
    print(f"Got a first tuple: {first_point}")
    print(f"It includes: X={first_point[0]}, Y={first_point[1]}, Z={first_point[2]}")
    print(f"Distance to center: {round(distance(first_point,(0,0,0)),4)}")
    print("Get a second set of coordinates")
    second_point=get_player_pos()
    print(f"Distance between the 2 sets of coordinates:{round(distance(first_point,second_point),4)}")



if __name__=="__main__":
    main()