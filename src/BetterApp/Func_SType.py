import Config_Var as Config
import math

def Func_STypeHabSeperate():
    try:
        Config.STypea_InnerBandLib = (math.sqrt(Config.Lm1/1.50))
        Config.STypea_InnerBandTory = (math.sqrt(Config.Lm1/1.10))
        Config.STypea_Earthesque = (math.sqrt(Config.Lm1/1.00))
        Config.STypea_OuterPoint = (math.sqrt(Config.Lm1/0.53))
        
        Config.STypeb_InnerBandLib = (math.sqrt(Config.Lm2/1.50))
        Config.STypeb_InnerBandTory = (math.sqrt(Config.Lm2/1.10))
        Config.STypeb_Earthesque = (math.sqrt(Config.Lm2/1.00))
        Config.STypeb_OuterPoint = (math.sqrt(Config.Lm2/0.53))
        # this could be optimised more but too bad! programs like these are childs play for even a toaster

    except ValueError:
        print("Invalid luminosity value for S-type habitable zone calculation")

def Func_STypeHabClosestapproachSep():
    try:
        Config.SType_Closestapproach = Config.seperation - (Config.STypea_OuterPoint + Config.STypeb_OuterPoint)
        if Config.SType_Closestapproach < 0:
            Config.Overlap = abs(Config.SType_Closestapproach)
        else:
            Config.Overlap = 0
        return Config.Overlap
         
    except ValueError:
        print("Invalid separation value for S-type closest approach calculation")

    try:
        if Config.Overlap > 0:
            print(f"Overlap detected: {Config.Overlap}")
        elif Config.Overlap > abs(Config.STypea_OuterPoint - Config.STypea_InnerBandLib):
            print(f"Overlap prohibits stable habitable zone")
        else:
            pass
    except AttributeError:
        pass
        