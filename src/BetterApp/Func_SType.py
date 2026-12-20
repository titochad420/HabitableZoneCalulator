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
        