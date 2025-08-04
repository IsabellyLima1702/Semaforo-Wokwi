from machine import Pin
from utime import sleep

print("Hello, World!")

vermelho = Pin(15, Pin.OUT)
amarelo = Pin(16, Pin.OUT)
verde = Pin(17, Pin.OUT)
while True:
    verde.on()
    print("Led ON!")
    sleep(20.0)
    verde.off()
    print("Led OFF!")
    sleep(0.5)
    
    amarelo.on()
    print("Led ON!")
    sleep(10.0)
    amarelo.off()
    print("Led OFF!")
    sleep(0.5)

    vermelho.on()
    print("Led ON!")
    sleep(7.0)
    vermelho.off()
    print("Led OFF!")
    sleep(0.5)