from print_char import *

def speed_calculation(target, distance):

    precision = 1.5
    
    max = 30000

    min = 10000
    max_dist = 2 * target

    if(0<=distance and distance < target-precision):
        return ((max-min)/target)*distance+min , 'right', False


    elif(target-precision<=distance and distance < target+precision):
        return 100000, 'left', True


    elif(target+precision<=distance and distance <= max_dist):
        return (2*max-min - ((max-min)/target)*distance),'left', False

    
    else :
        return min, 'left',False



def wave(speed, direction, pos):

    if(direction == "right"):

        pos = (pos+1)%4

        print_wave(pos)

        return pos

    elif(direction == "left"):

        pos = ((pos-1)%4)

        print_wave(pos)

        return pos

    


def print_wave(pos):

    if pos == 0 :

        print_case(1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0)

    if pos == 1 :

        print_case(0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0)

    if pos == 2 :

        print_case(0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0)

    if pos == 3 :

        print_case(0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1)

