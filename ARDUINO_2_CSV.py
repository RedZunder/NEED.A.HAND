import serial
import platform
import time
import datetime
import csv
import argparse

arg_parser = argparse.ArgumentParser(prog='ARDUINO2CSV',description="\nSave Arduino stream to a CSV file\n")
arg_parser.add_argument("--port","-p",help="Serial port for the Arduino",type=str)
arg_parser.add_argument("--freq","-f",help="How often to record data (in seconds)",type=float,default=0.01)

args = arg_parser.parse_args()


port=""
if not args.port:
    if platform.system() == "Linux":
        port="/dev/ttyUSB0"
    elif platform.system() == "Windows":
        port="COM1"
    if port=="":
        print("OS ERROR - NO PORT SELECTED")
        exit()
    print("defaulting to "+port)
else:
    port=args.port



try:
    ardu=serial.Serial(port,9600)
except serial.serialutil.SerialException:
    print(f"\n----SERIAL ERROR: PORT '{port}' NOT RECOGNIZED ----\n")
    exit()




data=[]

try:
    print(f"Recording every {args.freq*1000} ms")
    while True:
        time.sleep(args.freq)
        line=int(ardu.readline().decode("utf-8")[:-2])
        data.append([str(datetime.datetime.now().time()),line])

        print(str(datetime.datetime.now().time()),line)

except KeyboardInterrupt:
    ardu.close()
    print(data)
    fields=["Time","Data"]

    with open('ardu_data.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(fields)  # Write header
        writer.writerows(data)  # Write data rows
    print("\n\nExiting...")







