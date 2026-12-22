import Config_Var as Config
import math


def Func_soltype(): #this calculates habitable zone for single star code appended from legacy app   
    try:
        Config.InnerBandLib = math.sqrt(Config.Lm1 / 1.50)
        Config.InnerBandTory = math.sqrt(Config.Lm1 / 1.10)
        Config.Earthesque = math.sqrt(Config.Lm1 / 1.00)
        Config.OuterPoint = math.sqrt(Config.Lm1 / 0.53)
        print(f"InnerBandLib: {Config.InnerBandLib}")
        print(f"InnerBandTory: {Config.InnerBandTory}")
        print(f"Earthesque: {Config.Earthesque}")
        print(f"OuterPoint: {Config.OuterPoint}")
    except Exception as e:
            print(f"An error occurred: in Func_soltype: {e}") #note will be for dev eyes only