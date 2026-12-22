# logging for the app despite the name its for saving results to a file
import Config_Var as C

def save_results():
    with open("output.txt", "a") as f:
        f.write(f"Lm1: {C.Lm1}\n")

        if C.seperation is not None: #this will be a check for s-type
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
        elif C.seperation is None: #p-type check
            f.write("P-type system\n")
            f.write(f"Lm2: {C.Lm2}\n")
            f.write(f"Combined Lumenosty: {C.Combined_Luminosity}\n")
            f.write(f"P-type inner: {C.InnerBandLib}\n")
            f.write(f"P-type inner conservative: {C.InnerBandTory}\n")
            f.write(f"P-type earthesque: {C.Earthesque}\n")
            f.write(f"P-type outer: {C.OuterPoint}\n")
            f.write("\n")
        elif C.Combined_Luminosity is None:
            f.write("single star system\n")
            f.write(f"inner: {C.InnerBandLib}\n")
            f.write(f"inner conservative: {C.InnerBandTory}\n")
            f.write(f"earthesque: {C.Earthesque}\n")
            f.write(f"outer: {C.OuterPoint}\n")
            f.write("\n")

# seperation check is used for distinguishing s and p type systems because in an s-type system seperation matters alot more than in p-type where its more easy to think of it as a combined star with the two lumenosities added up This works alright unless the stars are very far apart (like alpha centauri/nova kirbani in the kss2 mod) but in that case then circumbinary habitability is impossible. Too Bad! use s-type then