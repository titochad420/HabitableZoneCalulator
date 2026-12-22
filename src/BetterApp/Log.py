# logging for the app despite the name its for saving results to a file
import Config_Var as C

def save_results(system_type):
    if system_type not in ("S", "P", "single"):
        raise ValueError(f"Unknown system type: {system_type}")

    with open("output.txt", "a") as f:
        f.write(f"Lm1: {C.Lm1}\n")

        if system_type == "S":
            f.write("S-type system\n")
            f.write(f"Lm2: {C.Lm2}\n")
            f.write(f"Seperation: {C.seperation}\n")
            f.write(f"Closest approach: {C.SType_Closestapproach}\n")
            f.write(f"Star 1 inner: {C.STypea_InnerBandLib}\n")
            f.write(f"Star 1 inner conservative: {C.STypea_InnerBandTory}\n")
            f.write(f"star 1 earthesque: {C.STypea_Earthesque}\n")
            f.write(f"Star 1 outer: {C.STypea_OuterPoint}\n")
            f.write(f"Star 2 inner: {C.STypeb_InnerBandLib}\n")
            f.write(f"Star 2 inner conservative: {C.STypeb_InnerBandTory}\n")
            f.write(f"Star 2 earthesque: {C.STypeb_Earthesque}\n")
            f.write(f"Star 2 outer: {C.STypeb_OuterPoint}\n")
            f.write(f"Overlap: {C.Overlap}\n")
            f.write("\n")
        elif system_type == "P":
            f.write("P-type system\n")
            f.write(f"Lm2: {C.Lm2}\n")
            f.write(f"Combined Lumenosty: {C.Combined_Luminosity}\n")
            f.write(f"P-type inner: {C.InnerBandLib}\n")
            f.write(f"P-type inner conservative: {C.InnerBandTory}\n")
            f.write(f"P-type earthesque: {C.Earthesque}\n")
            f.write(f"P-type outer: {C.OuterPoint}\n")
            f.write("\n")
        else:
            f.write("single star system\n")
            f.write(f"inner: {C.InnerBandLib}\n")
            f.write(f"inner conservative: {C.InnerBandTory}\n")
            f.write(f"earthesque: {C.Earthesque}\n")
            f.write(f"outer: {C.OuterPoint}\n")
            f.write("\n")
