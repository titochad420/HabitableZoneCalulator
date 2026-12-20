import Config_Var as Config
import math



def Func_Ptype():
    try:
        Config.Combined_Luminosity = (float(Config.Lm1) + float(Config.Lm2))
        print(Config.Combined_Luminosity)
        Config.InnerBandLib = math.sqrt(Config.Combined_Luminosity / 1.50)
        Config.InnerBandTory = math.sqrt(Config.Combined_Luminosity / 1.10)
        Config.Earthesque = math.sqrt(Config.Combined_Luminosity / 1.00)
        Config.OuterPoint = math.sqrt(Config.Combined_Luminosity / 0.53)
    except Exception as e:
        print(f"An error occurred: in Func_Ptype: {e}")


Func_Ptype()