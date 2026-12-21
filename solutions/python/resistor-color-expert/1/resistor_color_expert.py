def resistor_label(colors):
    toldict={"grey":"±0.05%",
            "violet":"±0.1%",
            "blue":"±0.25%",
            "green":"±0.5%",
            "brown":"±1%",
            "red":"±2%",
            "gold":"±5%",
            "silver":"±10%",}
    colorlist=["black","brown","red","orange","yellow","green","blue","violet","grey","white"]
    labelfirst=""
    labelfinal=""
    
    if len(colors)==1:
        labelfirst+=f"{colorlist.index(colors[0])} ohms"
        labelfinal=labelfirst
    else:
        if len(colors)==4:
            labelfirst+=str(colorlist.index(colors[0]))+str(colorlist.index(colors[1]))+str(0)*colorlist.index(colors[2])
        if len(colors)==5:
            labelfirst+=str(colorlist.index(colors[0]))+str(colorlist.index(colors[1]))+(str(colorlist.index(colors[2])))+(str(0)*colorlist.index(colors[3]))
        current=""
        
        if len(labelfirst)<4:
            labelfinal+=labelfirst+" ohms"
        if len(labelfirst) in range(4,7):
            for count, char in enumerate(labelfirst[-1::-1]):
                if char!="0":
                    indexhold=len(labelfirst)-count
                    break
            for char in labelfirst[0:indexhold]:
                if char==labelfirst[-3]:
                    labelfinal+="."
                labelfinal+=char
            labelfinal+=" kiloohms"
        if len(labelfirst)>6:
            for count, char in enumerate(labelfirst[-1::-1]):
                if char!="0":
                    indexhold=len(labelfirst)-count
                    break
            for char in labelfirst[0:indexhold]:
                if char==labelfirst[-6]:
                    labelfinal+="."
                labelfinal+=char
            labelfinal+=" megaohms"
        labelfinal+=f" {toldict[colors[-1]]}"
                
    return labelfinal