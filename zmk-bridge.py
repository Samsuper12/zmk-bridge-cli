#!/usr/bin/env python3


import serial
import serial.tools.list_ports
import argparse

def list_devices():
    ports = serial.tools.list_ports.comports()
    print(f"Found ports:")

    for port in ports:
        print(f"{port.device} - {port.description}")

    for port in ports:
        if "CDC" in port.description or "USB" in port.description:
            ser = serial.Serial(port.device, baudrate=115200, timeout=1)
            ser.write(b"ZMK_BRIDGE_HANDSHAKE\n")
            response = ser.readline()
            print("Got:", response.decode(errors="ignore"))
            break

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-l", "--list", action="store_true", help="Display connected ZMK devices with the bridge module")

    args = parser.parse_args();
    if args.list:
        list_devices()


if __name__ == "__main__":
    main()

