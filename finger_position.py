def pos_finger(sensor_value_left, sensor_value_right):



    if(sensor_value_left == 1 and sensor_value_right == 0) :
        return "right"

    elif(sensor_value_left == 0 and sensor_value_right == 1) :
        return "left"

    elif((sensor_value_left == 1 and sensor_value_right == 1) or (sensor_value_left == 0 and sensor_value_right == 0)) :
        return "pause"

    else:
        return "pause"



def letter_move(pos_text, pos_char, pos_finger, auto_speed=4):

    if pos_finger == "pause" :
        new_value = False                     

    elif pos_finger != pos_char :
        pos_text = pos_text+1
        new_value = True

        if pos_char == "right" :
            pos_char = "left"

        else :
            pos_char = "right"

    elif pos_finger == pos_char :
        pos_text = pos_text
        new_value = False

    return pos_text,pos_char, new_value