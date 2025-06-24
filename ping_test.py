#! /usr/bin/python3
# Garret Arcoraci
# May 17, 2021

import subprocess
import os
#
# netifaces is not a standard Python module - you can find
# installation materials and instructions at
# https://pypi.org/project/netifaces/
#
# you will also need the python3-devel package installed
# BEFORE you attempt to install netifaces
#
# dnf -y install python3-devel (RHEL-8 or RockyOS-8)
# or
# apt -y install python3-devel (Ubuntu)
import netifaces

#
# find our network gateway/router
def FindGateway():
    gateway = '127.0.0.1'  # bogus value that will give false success
    gateway = netifaces.gateways()
    gateway = gateway["default"][netifaces.AF_INET][0]
    return(gateway)

answer = ""

while answer != "quit":

    os.system("clear")
    print("\t**************************************")
    print("\t******" + "\33[92m" + " Ping Test Troubleshooter " + "\33[0m" + "******")
    print("\t**************************************\n")
    print("\nEnter Selection:\n")
    print("\t1 - Test connectivity to your gateway.")
    print("\t2 - Test for remote connectivity.")
    print("\t3 - Test for DNS resolution.")
    print("\t4 - Display gateway IP Address.\n")

    answer = input(
        "Please enter a "
        + "\33[1m"
        + "\33[92m"
        + "number (1-4)"
        + "\33[0m"
        + " or"
        + "\33[1m"
        + "\33[92m"
        + ' "Q/q" '
        + "\33[0m"
        + "to quit the program.\t"
    )

    if answer == "1":
        os.system("clear")
        gateway = FindGateway()
        print("Testing Connectivity to your gateway ("+gateway+") ...\n")
        os.system("sleep 3")
        test = subprocess.run(
            ["ping", "-c", "1", gateway ], stdout=subprocess.DEVNULL
        )
        os.system("clear")
        print("Running test, please wait.\n")
        os.system("sleep 3")
        if test.returncode == 0:
            print(
                "Please inform your system administrator that the test was"
                + "\33[1m"
                + "\33[93m"
                + " SUCCESSFUL"
                + "\33[0m"
                + "!\n"
            )
            os.system("sleep 3")
        else:
            print(
                "Please inform your system administrator the test has"
                + "\33[1m"
                + "\33[91m"
                + " FAILED"
                + "\33[0m"
                + "!\n"
            )
            os.system("sleep 3")
    elif answer == "2":
        os.system("clear")
        print("Testing for remote connectivity... trying IP address 8.8.8.8.\n")
        os.system("sleep 3")
        test = subprocess.run(["ping", "-c", "1", "8.8.8.8"], stdout=subprocess.DEVNULL)
        os.system("clear")
        print("Running test, please wait.\n")
        os.system("sleep 3")
        if test.returncode == 0:
            print(
                "Please inform your system administrator that the test was"
                + "\33[1m"
                + "\33[93m"
                + " SUCCESSFUL"
                + "\33[0m"
                + "!\n"
            )
            os.system("sleep 3")
        else:
            print(
                "Please inform your system administrator the test has"
                + "\33[1m"
                + "\33[91m"
                + " FAILED"
                + "\33[0m"
                + "!\n"
            )
            os.system("sleep 3")
    elif answer == "3":
        os.system("clear")
        print("Resolving DNS: trying URL... www.google.com.\n")
        os.system("sleep 3")
        test = subprocess.run(
            ["ping", "-c", "1", "www.google.com"], stdout=subprocess.DEVNULL
        )
        os.system("clear")
        print("Running Test, please wait.\n")
        os.system("sleep 2")
        if test.returncode == 0:
            print(
                "Please inform your system administrator that the test was"
                + "\33[1m"
                + "\33[93m"
                + " SUCCESSFUL"
                + "\33[0m"
                + "!\n"
            )
            os.system("sleep 3")
        else:
            print(
                "Please inform your system administrator the test has"
                + "\33[1m"
                + "\33[91m"
                + " FAILED"
                + "\33[0m"
                + "!"
            )
            os.system("sleep 3")
    elif answer == "4":
        os.system("clear")
        gateway = FindGateway()
        print("\nYour gateway IP address is " + "\33[93m" + gateway + "\33[0m" + ".")
        os.system("sleep 2")
        os.system("clear")
    elif answer == "Q" or answer == "q":
        os.system("clear")
        print(
            "\nQuiting program: returning to shell.\n"
            + "\33[93m"
            + " \nHave a wonderful day"
            + "!"
            + "\033[0m"
        )
        os.system("sleep 3")
        os.system("clear")
        answer = "quit"
    else:
        print(
            "\nYou entered an "
            + "\33[1m"
            + "\33[91m"
            + "invalid option"
            + "\33[0m"
            + "!\n"
        )
        print("Please select a number between 1 through 4.")
        os.system("sleep 3")
