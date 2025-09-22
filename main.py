
from machine import Pin,SPI,PWM,ADC
import framebuf
import time
import os

BL = 13
DC = 8
RST = 12
MOSI = 11
SCK = 10
CS = 9


POT_PIN = Pin(26, Pin.IN)
ADC = ADC(POT_PIN)

class LCD_1inch3(framebuf.FrameBuffer):
    def __init__(self):
        self.width = 240
        self.height = 240
        
        self.cs = Pin(CS,Pin.OUT)
        self.rst = Pin(RST,Pin.OUT)
        
        self.cs(1)
        self.spi = SPI(1)
        self.spi = SPI(1,1000_000)
        self.spi = SPI(1,100000_000,polarity=0, phase=0,sck=Pin(SCK),mosi=Pin(MOSI),miso=None)
        self.dc = Pin(DC,Pin.OUT)
        self.dc(1)
        self.buffer = bytearray(self.height * self.width * 2)
        super().__init__(self.buffer, self.width, self.height, framebuf.RGB565)
        self.init_display()
        
        self.red   =   0x07E0
        self.green =   0x001f
        self.blue  =   0xf800
        self.white =   0xffff
        
    def write_cmd(self, cmd):
        self.cs(1)
        self.dc(0)
        self.cs(0)
        self.spi.write(bytearray([cmd]))
        self.cs(1)

    def write_data(self, buf):
        self.cs(1)
        self.dc(1)
        self.cs(0)
        self.spi.write(bytearray([buf]))
        self.cs(1)

    def init_display(self):
        """Initialize dispaly"""  
        self.rst(1)
        self.rst(0)
        self.rst(1)
        
        self.write_cmd(0x36)
        self.write_data(0x70)

        self.write_cmd(0x3A) 
        self.write_data(0x05)

        self.write_cmd(0xB2)
        self.write_data(0x0C)
        self.write_data(0x0C)
        self.write_data(0x00)
        self.write_data(0x33)
        self.write_data(0x33)

        self.write_cmd(0xB7)
        self.write_data(0x35) 

        self.write_cmd(0xBB)
        self.write_data(0x19)

        self.write_cmd(0xC0)
        self.write_data(0x2C)

        self.write_cmd(0xC2)
        self.write_data(0x01)

        self.write_cmd(0xC3)
        self.write_data(0x12)   

        self.write_cmd(0xC4)
        self.write_data(0x20)

        self.write_cmd(0xC6)
        self.write_data(0x0F) 

        self.write_cmd(0xD0)
        self.write_data(0xA4)
        self.write_data(0xA1)

        self.write_cmd(0xE0)
        self.write_data(0xD0)
        self.write_data(0x04)
        self.write_data(0x0D)
        self.write_data(0x11)
        self.write_data(0x13)
        self.write_data(0x2B)
        self.write_data(0x3F)
        self.write_data(0x54)
        self.write_data(0x4C)
        self.write_data(0x18)
        self.write_data(0x0D)
        self.write_data(0x0B)
        self.write_data(0x1F)
        self.write_data(0x23)

        self.write_cmd(0xE1)
        self.write_data(0xD0)
        self.write_data(0x04)
        self.write_data(0x0C)
        self.write_data(0x11)
        self.write_data(0x13)
        self.write_data(0x2C)
        self.write_data(0x3F)
        self.write_data(0x44)
        self.write_data(0x51)
        self.write_data(0x2F)
        self.write_data(0x1F)
        self.write_data(0x1F)
        self.write_data(0x20)
        self.write_data(0x23)
        
        self.write_cmd(0x21)

        self.write_cmd(0x11)

        self.write_cmd(0x29)

    def show(self):
        self.write_cmd(0x2A)
        self.write_data(0x00)
        self.write_data(0x00)
        self.write_data(0x00)
        self.write_data(0xef)
        
        self.write_cmd(0x2B)
        self.write_data(0x00)
        self.write_data(0x00)
        self.write_data(0x00)
        self.write_data(0xEF)
        
        self.write_cmd(0x2C)
        
        self.cs(1)
        self.dc(1)
        self.cs(0)
        self.spi.write(self.buffer)
        self.cs(1)
        
def zero(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+10)+space,100,10,10,LCD.red) # 2
    LCD.fill_rect(((pos*50)+10)+space,110,10,10,LCD.red) # 2
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    LCD.fill_rect(((pos*50)+40)+space,120,10,10,LCD.red)
    LCD.fill_rect(((pos*50)+10)+space,120,10,10,LCD.red)
    
    LCD.fill_rect(((pos*50)+10)+space,130,10,10,LCD.red) # 5
    LCD.fill_rect(((pos*50)+10)+space,140,10,10,LCD.red) # 5

    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
    LCD.fill_rect(((pos*50)+20)+space,150,10,10,LCD.red) # 7
    LCD.fill_rect(((pos*50)+30)+space,150,10,10,LCD.red) # 7

def one(pos,space):
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3

    LCD.fill_rect(((pos*50)+40)+space,120,10,10,LCD.red)

    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
def two(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4
    
    LCD.fill_rect(((pos*50)+10)+space,130,10,10,LCD.red) # 5
    LCD.fill_rect(((pos*50)+10)+space,140,10,10,LCD.red) # 5

    LCD.fill_rect(((pos*50)+20)+space,150,10,10,LCD.red) # 7
    LCD.fill_rect(((pos*50)+30)+space,150,10,10,LCD.red) # 7

def three(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4

    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
    LCD.fill_rect(((pos*50)+20)+space,150,10,10,LCD.red) # 7
    LCD.fill_rect(((pos*50)+30)+space,150,10,10,LCD.red) # 7

def four(pos,space):
    LCD.fill_rect(((pos*50)+10)+space,100,10,10,LCD.red) # 2
    LCD.fill_rect(((pos*50)+10)+space,110,10,10,LCD.red) # 2
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4

    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
def five(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+10)+space,100,10,10,LCD.red) # 2
    LCD.fill_rect(((pos*50)+10)+space,110,10,10,LCD.red) # 2
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4
    
    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
    LCD.fill_rect(((pos*50)+20)+space,150,10,10,LCD.red) # 7
    LCD.fill_rect(((pos*50)+30)+space,150,10,10,LCD.red) # 7

def six(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+10)+space,100,10,10,LCD.red) # 2
    LCD.fill_rect(((pos*50)+10)+space,110,10,10,LCD.red) # 2
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4
    
    LCD.fill_rect(((pos*50)+10)+space,130,10,10,LCD.red) # 5
    LCD.fill_rect(((pos*50)+10)+space,140,10,10,LCD.red) # 5

    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
    LCD.fill_rect(((pos*50)+20)+space,150,10,10,LCD.red) # 7
    LCD.fill_rect(((pos*50)+30)+space,150,10,10,LCD.red) # 7
    
def seven(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    
    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
def eight(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+10)+space,100,10,10,LCD.red) # 2
    LCD.fill_rect(((pos*50)+10)+space,110,10,10,LCD.red) # 2
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4
    
    LCD.fill_rect(((pos*50)+10)+space,130,10,10,LCD.red) # 5
    LCD.fill_rect(((pos*50)+10)+space,140,10,10,LCD.red) # 5

    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
    LCD.fill_rect(((pos*50)+20)+space,150,10,10,LCD.red) # 7
    LCD.fill_rect(((pos*50)+30)+space,150,10,10,LCD.red) # 7

def nine(pos,space):
    LCD.fill_rect(((pos*50)+20)+space,90,10,10,LCD.red) # 1
    LCD.fill_rect(((pos*50)+30)+space,90,10,10,LCD.red) # 1
    
    LCD.fill_rect(((pos*50)+10)+space,100,10,10,LCD.red) # 2
    LCD.fill_rect(((pos*50)+10)+space,110,10,10,LCD.red) # 2
    
    LCD.fill_rect(((pos*50)+40)+space,100,10,10,LCD.red) # 3
    LCD.fill_rect(((pos*50)+40)+space,110,10,10,LCD.red) # 3
    
    LCD.fill_rect(((pos*50)+30)+space,120,10,10,LCD.red) # 4
    LCD.fill_rect(((pos*50)+20)+space,120,10,10,LCD.red) # 4
    
    LCD.fill_rect(((pos*50)+40)+space,130,10,10,LCD.red) # 6
    LCD.fill_rect(((pos*50)+40)+space,140,10,10,LCD.red) # 6
    
    
def draw_segment(num, pos):
    if pos < 2:
        space = 5
    else:
        space = 25
    
    if num == 0:
        zero(pos,space)
    elif num == 1:
        one(pos,space)
    elif num == 2:
        two(pos,space)
    elif num == 3:
        three(pos,space)
    elif num == 4:
        four(pos,space)
    elif num == 5:
        five(pos,space)
    elif num == 6:
        six(pos,space)
    elif num == 7:
        seven(pos,space)
    elif num == 8:
        eight(pos,space)
    elif num == 9:
        nine(pos,space)

def draw_colon():
    LCD.fill_rect(115,110,10,10,LCD.red)
    LCD.fill_rect(115,130,10,10,LCD.red)
    
def draw_pointer(pos):
    if pos == 3:
        LCD.fill_rect(190,180,10,10,LCD.red)
        LCD.fill_rect(200,170,10,10,LCD.red)
        LCD.fill_rect(210,180,10,10,LCD.red)
    elif pos == 2:
        LCD.fill_rect(140,180,10,10,LCD.red)
        LCD.fill_rect(150,170,10,10,LCD.red)
        LCD.fill_rect(160,180,10,10,LCD.red)
    elif pos == 1:
        LCD.fill_rect(70,180,10,10,LCD.red)
        LCD.fill_rect(80,170,10,10,LCD.red)
        LCD.fill_rect(90,180,10,10,LCD.red)
    elif pos == 0:
        LCD.fill_rect(20,180,10,10,LCD.red)
        LCD.fill_rect(30,170,10,10,LCD.red)
        LCD.fill_rect(40,180,10,10,LCD.red)

if __name__=='__main__':
    setting_time = True
    
    pwm = PWM(Pin(BL))
    pwm.freq(1000)
    pwm.duty_u16(32768)#max 65535

    LCD = LCD_1inch3()
    #color BRG
    LCD.fill(LCD.white)
    LCD.show()
    
    val = 0
        
    while setting_time:
        readings = []
        for i in range(1):
            readings.append(ADC.read_u16())
            time.sleep(0.1)
        POT_VALUE = sum(readings)/1
        
        if POT_VALUE > (65000/10)*9:
            if val != 9:
                val = 9
        elif POT_VALUE > (65000/10)*8:
            if val != 8:
                val = 8
        elif POT_VALUE > (65000/10)*7:
            if val != 7:
                val = 7
        elif POT_VALUE > (65000/10)*6:
            if val != 6:
                val = 6
        elif POT_VALUE > (65000/10)*5:
            if val != 5:
                val = 5
        elif POT_VALUE > (65000/10)*4:
            if val != 4:
                val = 4
        elif POT_VALUE > (65000/10)*3:
            if val != 3:
                val = 3
        elif POT_VALUE > (65000/10)*2:
            if val != 2:
                val = 2
        elif POT_VALUE > (65000/10)*1:
            if val != 1:
                val = 1
        else:
            if val != 0:
                val = 0
            
        print(POT_VALUE)
        print(val)
        
        LCD.fill(LCD.white)
        draw_segment(val,0)
        draw_segment(val,1)
        draw_segment(val,2)
        draw_segment(val,3)
        draw_pointer(0)
        LCD.show()
                
        time.sleep(0.1)
