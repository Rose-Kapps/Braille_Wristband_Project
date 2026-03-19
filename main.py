import RPi.GPIO as GPIO
import time


from braille_alphabet import *
from extract_text import *
from take_photo import *
from print_char import *
from wave_distance import *
from finger_position import *

GPIO.cleanup()

led1a = 12
led2a = 7
led3a = 8
led4a = 24  
led5a = 25  
led6a = 23

led1b = 13
led2b = 6
led3b = 5
led4b = 22  
led5b = 27  
led6b = 17

ledoffa = 16
ledoffb = 4

reflective_sensor_left = 18 
reflective_sensor_right = 15 

Trig = 20       #pins of the distance sensor  
Echo = 21

GPIO.setmode(GPIO.BCM)

GPIO.setup(led1a, GPIO.OUT)
GPIO.setup(led2a, GPIO.OUT)
GPIO.setup(led3a, GPIO.OUT)
GPIO.setup(led4a, GPIO.OUT)
GPIO.setup(led5a, GPIO.OUT)
GPIO.setup(led6a, GPIO.OUT)

GPIO.setup(led1b, GPIO.OUT)
GPIO.setup(led2b, GPIO.OUT)
GPIO.setup(led3b, GPIO.OUT)
GPIO.setup(led4b, GPIO.OUT)
GPIO.setup(led5b, GPIO.OUT)
GPIO.setup(led6b, GPIO.OUT)

GPIO.setup(ledoffa, GPIO.OUT)
GPIO.setup(ledoffb, GPIO.OUT)

GPIO.setup(reflective_sensor_left, GPIO.IN)
GPIO.setup(reflective_sensor_right, GPIO.IN)         

GPIO.setup(Trig,GPIO.OUT)
GPIO.setup(Echo,GPIO.IN)

GPIO.output(Trig, False)

pins_off()

state = "init"

#state = "test"                 #states used for debugging
#state = "test allumage leds" 
#state = "test display"

photo_path = "/home/pi/photos"

def disp_text(text):

    pos_text = 0
    pos_char = 'left'
    new_value = True 

    while(pos_text<len(text)):
        
        if new_value == True :
            print("display of letter ",text[pos_text], " at ", pos_char )
            try:
                a1 = braille_alphabet[text[pos_text]][0]
                a2 = braille_alphabet[text[pos_text]][1]
                a3 = braille_alphabet[text[pos_text]][2]
                a4 = braille_alphabet[text[pos_text]][3]
                a5 = braille_alphabet[text[pos_text]][4]
                a6 = braille_alphabet[text[pos_text]][5]
                
            except KeyError:     #in case the detected character is not recognized
                
                a1 = braille_alphabet['?'][0]
                a2 = braille_alphabet['?'][1]
                a3 = braille_alphabet['?'][2]
                a4 = braille_alphabet['?'][3]
                a5 = braille_alphabet['?'][4]
                a6 = braille_alphabet['?'][5]
                
            print_case_unique(a1, a2, a3, a4, a5, a6, pos_char)

        IRsensor_value_left = GPIO.input(reflective_sensor_left)
        IRsensor_value_right = GPIO.input(reflective_sensor_right)
        pos_text,pos_char, new_value = letter_move(pos_text, pos_char, pos_finger(IRsensor_value_left,IRsensor_value_right))



def get_distance(counter):
    repet = 10
    sum_distance = 0
    number_correct = 0
    max_wait_time = 0.02  # maximal time in s we wait the signal echo

    for x in range(repet): 

        # initialization of the sensor
        GPIO.output(Trig, True)
        time.sleep(0.00001)
        GPIO.output(Trig, False)

        debutImpulsion = time.time()
        start_time = time.time()
        while GPIO.input(Echo) == 0:
            debutImpulsion = time.time()
            counter += 1
            if time.time() - start_time > max_wait_time:
                debutImpulsion = None
                break

        if debutImpulsion is None:
            continue

        finImpulsion = time.time()
        start_time = time.time()
        while GPIO.input(Echo) == 1:
            finImpulsion = time.time()
            counter += 1
            if time.time() - start_time > max_wait_time:
                finImpulsion = None
                break

        if finImpulsion is None:
            continue

        distance = round((finImpulsion - debutImpulsion) * 340 * 100 / 2, 1)

        if distance <= 400:
            sum_distance += distance
            number_correct += 1

    if number_correct == 0:
        return 400, counter 
    else:
        return sum_distance / number_correct, counter


if __name__=="__main__":

    while True:
        
        if state == 'test':   ################## test for the waves 
            pos = 0
            counter = 0
            speed = 0
            optimal_dist = 30
            while True:
                distance, counter = get_distance(counter)
                print(distance)
                speed, dir,finished = speed_calculation(optimal_dist,distance)
                #counter += 1
                if counter >= speed :
                    pos = wave(speed,dir,pos)
                    counter = 0

        
        if state == 'test allumage leds':

            pins_on()                              ### test if all the pins can move up and down together
            print('pins on')
            time.sleep(2)

            pins_off()
            print('pins off')
            time.sleep(2)

            # print_case(1,0,0,0,0,0,0,0,0,0,0,0)   ### test if all the pins can move up and down independently
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,1,0,0,0,0,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,1,0,0,0,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,1,0,0,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,1,0,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,1,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(1,0,0,1,0,0,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,1,0,0,1,0,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,1,0,0,1,0,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,1,0,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,1,0,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,0,1,0,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,0,0,1,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,0,0,0,1,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,0,0,0,0,1)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,1,0,0,1,0,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,1,0,0,1,0)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)

            # print_case(0,0,0,0,0,0,0,0,1,0,0,1)
            # time.sleep(2)

            # pins_off()
            # print('pins off')
            # time.sleep(2)



        if state == 'test display':          #test used to measure the maximal actuation speed
            
            print('TEST DISPLAY')

            extracted_text = "abcdefghijklmnopqrstuvxyz"
            
            disp_text(extracted_text)
            
            print('display finished')




        
        if state == "init":
            print('init')
            while state == "init" :
                if(not(GPIO.input(reflective_sensor_left)) and not(GPIO.input(reflective_sensor_right))) : 
                    state = "wave"
                           
                            
                            
                            
                            
        if state == "wave":
            while state == "wave" :
                
                pos = 0
                counter = 0
                speed = 0
                optimal_dist = 15
                
                while True:
                    
                    distance, counter = get_distance(counter)
                    print(distance)                                      
                    speed, dir, finished = speed_calculation(optimal_dist,distance)
        
                    if finished == True :
                        pins_off()
                        state = "Capture"
                        break
                    if counter >= speed :
                        pos = wave(speed,dir,pos)
                        counter = 0    
                


            

        if state == "Capture":    
            try:

                print("taking the picture...")

                photo = capture_image(photo_path)
                
                pins_off()
                
                state = "Decryptage"

            except KeyboardInterrupt:

                print("Programm interrupted, no picture taken")

                state = "Erreur"



        elif state == "Decryptage":

            try:

                print("Decryptage")

                extracted_text = extract_text(photo)

                state = "Display"

            except KeyboardInterrupt:

                print("Programm interrupted, no picture taken")

                state = "Erreur"




            

        elif state == "Display":

            disp_text(extracted_text)
            
            print('display finished')

            state = "init"

        

        




        elif state == "Erreur":

            print("Error")

            time.sleep(10)

            state == "init"
            


