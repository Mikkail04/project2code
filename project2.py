tags = {
    "INDI", "NAME", "SEX", "BIRT", "DEAT",
    "FAMC", "FAMS", "FAM", "MARR", "HUSB",
    "WIFE", "CHIL", "DIV", "DATE", "HEAD", "TRLR",
    "NOTE", 
}

with open("My-Family-7-Jun-2026-023209703.ged", "r") as f:
    for line in f:
        line = line.strip()
        fields = line.split()
        level = fields[0]
        tag = fields[1]
        if tag in tags:
            valid = "Y"
        else:
            valid = "N"
        arguments = " ".join(fields[2:])
        
        if level == "0" and len(fields) >= 3 and fields[2] in ("INDI", "FAM"):
            tag = fields[2]
            arguments = fields[1]
            
        print("--> " + line)
        print(f"<-- {level}|{tag}|{valid}|{arguments}")