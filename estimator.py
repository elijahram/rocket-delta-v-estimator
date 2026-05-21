import math

def delta_v():

    while True:

        prompt = int(input("Would you like to select a rocket or enter your own values?\nPress 1 : Preset Rocket\nPress 2 : Enter my own values\nPress 3 : Exit\n"))
        
        if prompt == 1:
            rocket = int(input("Please select a rocket from the choices below:\nPress 1 : Falcon 9\nPress 2 : Falcon Heavy\nPress 3 : Saturn V\nPress 4 : Exit\n"))
            match rocket:
                case 1:
                    ve = 3050
                    m0 = 5.49e5
                    mf = 2.28e4
                case 2:
                    ve = 3050
                    m0 = 1.42e6
                    mf = 6.38e4
                case 3:
                    ve = 2550
                    m0 = 2.21e6
                    mf = 1.37e5
                case 4:
                    break
        elif prompt == 2:
            ve = int(input("Please enter the effective exhaust velocity (m/s): "))
            m0 = int(input("Please enter the initial mass, fully fueled (kg): "))
            mf = int(input("Please enter the final mass, after burn (kg): "))
        elif prompt == 3:
            break
        else:
            print("That is not a valid input. Please try again.")
            continue

        print(str(ve * math.log(m0 / mf)) + ' m/s')

delta_v()