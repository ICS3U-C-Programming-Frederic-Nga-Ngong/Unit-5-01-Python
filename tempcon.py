#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
# Converts from celcius to farenheit.


def tempcon():

    # Get the temperature from the user.
    usertemp_cel = float(input("Enter the temperature in celcius (C): "))

    # Convert it the farenheit.
    usertemp_far = ((9 / 5) * usertemp_cel) + 32

    # Display the result to the user
    print("The temperature in farhenheit is {} F ".format(usertemp_far))


def main():
    tempcon()


if __name__ == "__main__":

    main()
