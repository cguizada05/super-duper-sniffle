import serial
import time
import sys

PORT = 'COM5'
BAUD = 115200
def main():
try:
    ser = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)
    print(f"Connected to {PORT}.")
except:
    print(f"Error: Could not find the board on {PORT}.")
    exit()

ser.write(b"G91\n")
ser.write(b"M302 S0\n")
ser.write(b"M203 X600 Y600\n")
ser.write(b"M201 X5000 Y5000\n")
ser.write(b"M17\n")

print("Press 'f' to move forward, 'b' to move backwords, 'CTRL + C' to exit.")
def main(cmd):
    while True:
        cmd = sys.stdin.read(1)
        if not cmd:
            continue

        elif cmd == 'f':
            ser.write(b"G1 X10 Y10 Z5 E50 F9000\n")
            print("Forward")
        elif cmd == 'b':
            ser.write(b"G1 X-10 Y-10 Z-5 E-50 F9000\n")
            print("Backwards")
        elif cmd == 'X':
            ser.write(b"M18\n")
            print("Motors disabled.")
            break
        else:
            print("Input mismatch. Please try again!")
        
