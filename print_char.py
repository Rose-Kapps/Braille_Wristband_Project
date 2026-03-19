import RPi.GPIO as GPIO
import time

led1a = 12
led2a = 7
led3a = 8
led4a = 25
led5a = 24
led6a = 23

led1b = 13
led2b = 6
led3b = 5
led4b = 22
led5b = 27
led6b = 17

ledoffa = 16
ledoffb = 4

GPIO.cleanup()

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


def pins_off():
    GPIO.output(led1a, False)
    GPIO.output(led2a, False)
    GPIO.output(led3a, False)
    GPIO.output(led4a, False)
    GPIO.output(led5a, False)
    GPIO.output(led6a, False)

    GPIO.output(led1b, False)
    GPIO.output(led2b, False)
    GPIO.output(led3b, False)
    GPIO.output(led4b, False)
    GPIO.output(led5b, False)
    GPIO.output(led6b, False)

    GPIO.output(ledoffa, True)
    GPIO.output(ledoffb, True)
    time.sleep(0.1)
    GPIO.output(ledoffa, False)
    GPIO.output(ledoffb, False)


def pins_on():

    GPIO.output(ledoffa, False)
    GPIO.output(ledoffb, False)

    GPIO.output(led1a, True)
    GPIO.output(led2a, True)
    GPIO.output(led3a, True)
    GPIO.output(led4a, True)
    GPIO.output(led5a, True)
    GPIO.output(led6a, True)

    GPIO.output(led1b, True)
    GPIO.output(led2b, True)
    GPIO.output(led3b, True)
    GPIO.output(led4b, True)
    GPIO.output(led5b, True)
    GPIO.output(led6b, True)

def print_case(a1, a2, a3, a4, a5, a6, b1, b2, b3, b4, b5, b6):

    pins_off()

    GPIO.output(led1a, a1)
    GPIO.output(led2a, a2)
    GPIO.output(led3a, a3)
    GPIO.output(led4a, a4)
    GPIO.output(led5a, a5)
    GPIO.output(led6a, a6)

    GPIO.output(led1b, b1)
    GPIO.output(led2b, b2)
    GPIO.output(led3b, b3)
    GPIO.output(led4b, b4)
    GPIO.output(led5b, b5)
    GPIO.output(led6b, b6)



    

def print_case_unique(a1, a2, a3, a4, a5, a6, pos):

    pins_off()

    if pos == "left" :
        
        GPIO.output(led1a, a1)
        GPIO.output(led2a, a2)
        GPIO.output(led3a, a3)
        GPIO.output(led4a, a4)
        GPIO.output(led5a, a5)
        GPIO.output(led6a, a6)
    
    if pos == "right" :

        GPIO.output(led1b, a1)
        GPIO.output(led2b, a2)
        GPIO.output(led3b, a3)
        GPIO.output(led4b, a4)
        GPIO.output(led5b, a5)
        GPIO.output(led6b, a6)

