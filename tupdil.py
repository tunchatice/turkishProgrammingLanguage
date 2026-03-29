output = ""
yedek=""
#define the conditions    
tupdilwords={"artı":0, "eksi":1, "çarp":2, "bölü":3, "metin":4}
turkishalphabet={
    'A': 0, 'a': 0, 'B': 1, 'b': 1, 'C': 2, 'c': 2, 'Ç': 3, 'ç': 3, 'D': 4, 'd': 4, 
    'E': 5, 'e': 5, 'F': 6, 'f': 6, 'G': 7, 'g': 7, 'Ğ': 8, 'ğ': 8, 'H': 9, 'h': 9,
    'I': 10, 'ı': 10, 'İ': 11, 'i': 11, 'J': 12, 'j': 12, 'K': 13, 'k': 13, 'L': 14, 
    'l': 14, 'M': 15, 'm': 15, 'N': 16, 'n': 16, 'O': 17, 'o': 17, 'Ö': 18, 'ö': 18, 
    'P': 19, 'p': 19, 'R': 20, 'r': 20, 'S': 21, 's': 21, 'Ş': 22, 'ş': 22, 'T': 23, 
    't': 23, 'U': 24, 'u': 24, 'Ü': 25, 'ü': 25, 'V': 26, 'v': 26, 'Y': 27, 'y': 27, 
    'Z': 28, 'z': 28}
varturu={}
typeofvariable={}
vardct={}
valuel=["tam-sayı", "reel-sayı","metin"]
def lowerf(text):
    new=""
    for i in text:
        if i=="İ":
            new+="i"
        elif i=="I":
            new+="ı"
        else:
            new+=i.lower()
    text=new
    return text 
#im converting to number to make operations
def conversiontointeger(name):
    new=""
    for i in name:
        if i==".":
            new+=""
        else:
            new+=i
    name=int(new)
    return name
#im converting to number back to tüpdilverse to make operations
def integertotamsayı(name):
    strname=str(abs(name))
    result=""
    c=0
    for i in reversed(strname):
        if c>0 and c%3==0:
            result="."+result
        result=i+result
        c+=1
    if name<0:
        result="-"+result
    return result
#im converting to number to float make operations
def conversiontofloat(name):
    new=''
    for ch in name:
        if ch==".":
            new+=""
        elif ch==",":
            new+="."
        else:
            new+=ch
    name=float(new)
    return name
#im converting the number to tüpdil verse to make operations
def floattoreelsayı(number):
    new = str(number)
    is_negative = new[0] == '-'
    if is_negative:
        new = new[1:]
    if '.' in new:
        integer, decimal = new.split('.')
    else:
        integer, decimal = new, ''
    integer_part_with_dots = ''
    while len(integer) > 3:
        integer_part_with_dots = '.' + integer[-3:] + integer_part_with_dots
        integer = integer[:-3]
    integer_part_with_dots = integer + integer_part_with_dots
    result = ('-' if is_negative else '') + integer_part_with_dots
    if decimal:
        result += ',' + decimal
    return result
#check if var
def varcheck(name):
    for i in name:
        if i not in turkishalphabet:
            return False        
    if len(name)>20:
        return False
    if name in tupdilwords:
        return False
    return "var"
#check if metin
def metiin(name):
    #1 it can take the given characters 2
    karakterler={'A': 0, 'B': 0, 'C': 0, 'Ç': 0, 'D': 0, 'E': 0, 'F': 0, 'G': 0, 'Ğ': 0, 
                 'H': 0, 'I': 0, 'İ': 0, 'J': 0, 'K': 0, 'L': 0, 'M': 0, 'N': 0, 'O': 0, 
                 'Ö': 0, 'P': 0, 'R': 0, 'S': 0, 'Ş': 0, 'T': 0, 'U': 0, 'Ü': 0, 'V': 0, 
                 'Y': 0, 'Z': 0, 'a': 0, 'b': 0, 'c': 0, 'ç': 0, 'd': 0, 'e': 0, 'f': 0, 'g': 0, 'ğ': 0, 
                 'h': 0, 'ı': 0, 'i': 0, 'j': 0, 'k': 0, 'l': 0, 'm': 0, 'n': 0, 'o': 0, 
                 'ö': 0, 'p': 0, 'r': 0, 's': 0, 'ş': 0, 't': 0, 'u': 0, 'ü': 0, 'v': 0, 
                 'y': 0, 'z': 0, " ":0,",":0,".":0, ":":0,";":0, "0":0, 
                 "1":0, "2":0, "3":0, "4":0, "5":0, "6":0, "7":0, "8":0, "9":0}
    if name[0]!="!" or name[-1]!="!":
        return False
    if len(name)>52:
        return False
    for i in range(1,len(name)-1):
        if not name[i] in karakterler:
            return False
    return "metin"
#check if tamsayı
def tamsayi(name):
    #1. it can only take numbers as characters 2. it should be in between -10000 and 10000
    possiblech=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",".","-"]
    for ch in name:
        if ch not in possiblech:
            return False
    if "-" not in name:
        if len(name)<=3:
            if "." in name:
                return False
        if len(name)>3:
            if "." not in name:
                return False
            if len(name.split("."))>2:
                return False
            if not (len((name.split("."))[1])==3 and (len((name.split("."))[0])==1 or len((name.split("."))[0])==2)):
                return False
    else:
        if len(name)<=4:
            if "." in name:
                return False
        if len(name)>4:
            if "." not in name:
                return False
            if len(name.split("."))>2:
                return False
            if not (len((name.split("."))[1])==3 and (len((name.split("."))[0])==2 or len((name.split("."))[0])==3)):
                return False
    newname=conversiontointeger(name)
    if not -10000<=newname<=10000:
        return False
    return "tam-sayı"
#check if reelsayı
def reelsayi(name):
    #1.floats cant start with ',' '.' or there cant be more than 1 comma 2. cant include anything other than comma dot or number
    #3. if the digit of the number is greater than 3 it should include a dot for each 3 digits 4.it cant include more than 3 digits after the comma.
    #5. it cant be greater than 10000.000 or smaller than -10000.000 
    possiblech={"-":0,".":0, ",":0, "0":0, "1":0, "2":0, "3":0, "4":0, "5":0, "6":0, "7":0, "8":0, "9":0}
    if name[0]=="," or name[0]==".":#rule1
        return False
    for ch in name:
        if ch not in possiblech:#r2
            return False
        if ch==",":
            location=name.index(ch)#ill store the index of the comma to check if dots are placed correctly
            possiblech[","]=possiblech[","]+1
    if possiblech[","]!=1:#r1
        return False
    for i in range(len(name)):
        if name[i]==".":#r3
            if i>location:
                return False
            if ((location-i)%4)!=0:
                return False
        if (location-i)%4==0 and i<location:
            if name[i]!=".":
                return False
    if len(name.split(",")[1])>3:#4
        return False
    name=conversiontofloat(name)#r5
    if name<(-10000.000) or name>(10000.000):
        return False
    return "reel-sayı"
#if there happens to be space between exclamation marks it might be a problem, this function handles that
def handlingspaceinmetin(line):
        if "!" not in line:
            wordslst=line.split()
            return wordslst
        else:
            occurence={"!":0}
            indexlst=[]
            for i in range(len(line)):
                if line[i]=="!":
                    indexlst.append(i)
                    occurence["!"]=occurence["!"]+1
            if occurence["!"]%2!=0:
                return False
            else:
                s=0
                wordlst=[]
                for e in range(0,len(indexlst),2):
                    start,end=indexlst[e],indexlst[e+1]
                    metin=line[start:end+1]
                    words=line[s:start].split()
                    for word in words:
                        wordlst.append(word)
                    wordlst.append(line[start:end+1])
                    s=end+1
                words=line[s:].split()
                for word in words:
                    wordlst.append(word)
                return wordlst
#substraction  of str we have seen this in class
def subtractstr(str1,str2):
  s_loc = str1.find(str2)
  s_loc_list=list()
  while s_loc!=-1:
    s_loc_list.append(s_loc)
    s_loc = str1.find(str2,s_loc+1)
  loc_all=set()
  for s_loc in s_loc_list:
    for i in range(0,len(str2)):
      loc_all.add(s_loc+i)
  res_str=''
  for i in range(len(str1)):
    if not i in loc_all:
      res_str+=str1[i]
  return res_str
#decide the type of the given statement
def typecheck(name):
    if tamsayi(name)==False and reelsayi(name)==False and metiin(name)==False and varcheck(name)==False:
        return False
    elif tamsayi(name)=="tam-sayı" and reelsayi(name)==False and metiin(name)==False and varcheck(name)==False:
        return "tam-sayı" 
    elif tamsayi(name)==False and reelsayi(name)=="reel-sayı" and metiin(name)==False and varcheck(name)==False:
        return "reel-sayı"
    elif tamsayi(name)==False and reelsayi(name)==False and metiin(name)=="metin" and varcheck(name)==False:
        return "metin"
    elif tamsayi(name)==False and reelsayi(name)==False and metiin(name)==False and varcheck(name)=="var":
        return "var"
    else:
        return False
#if op is valid
def opcheck(name):
    oplst=["artı", "eksi","çarp", "bölü"]
    if name not in oplst:
        return False
    else:
        return True
#if the expr is valid
def expr(name):
    if handlingspaceinmetin(name)==False:
        return False
    else:
        lst=handlingspaceinmetin(name)
        if len(lst)==1:
            if typecheck(name)=="var" or (typecheck(name) in valuel):
                return True
            else:
                return False
        elif len(lst)%2==1:
            currenttype=typecheck(lst[0])
            for i in range(0,len(lst)-1,2):
                left,opr,right=lst[i],lst[i+1],lst[i+2]
                if typecheck(left)=="var" and opcheck(opr)==True and typecheck(right)=="var":
                    if left in varturu and right in varturu :
                        currenttype="var"
                    else:
                        return False
                elif (typecheck(left) in valuel) and (typecheck(right) in valuel) and opcheck(opr)==True:
                    if opr=="artı":
                        if currenttype=="tam-sayı" and typecheck(right)=="tam-sayı":
                            currenttype="tam-sayı"
                        elif currenttype=="tam-sayı" and typecheck(right)=="reel-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="tam-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                            currenttype="reel-sayı"
                        elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                            currenttype="metin"
                        elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                            currenttype="metin"
                        elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                            currenttype="metin"
                        elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                                currenttype="metin"
                        else:#metin metin
                            currenttype="metin"
                    elif opr=="eksi":
                        if currenttype=="tam-sayı" and typecheck(right)=="tam-sayı":
                            currenttype="tam-sayı"
                        elif currenttype=="tam-sayı" and typecheck(right)=="reel-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="tam-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                            currenttype="reel-sayı"
                        elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                            currenttype="metin"
                        elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                            currenttype="metin"
                        elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                            currenttype="metin"
                        elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                            currenttype="metin"
                        else:#metin metin
                            currenttype="metin"
                    elif opr=="çarp":
                        if currenttype=="tam-sayı" and typecheck(right)=="tam-sayı":
                            currenttype="reel-sayı"
                        elif currenttype=="tam-sayı" and typecheck(right)=="reel-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="tam-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                            currenttype="reel-sayı"
                        elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                            return False
                        elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                            return False
                        elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                            currenttype="metin"
                        elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                            currenttype="metin"
                        else:#metin metin
                            return False
                    else:#bölü
                        if currenttype=="tam-sayı" and typecheck(right)=="tam-sayı":
                            currenttype="reel-sayı"
                        elif currenttype=="tam-sayı" and typecheck(right)=="reel-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="tam-sayı":
                            return False
                        elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                            currenttype="reel-sayı"
                        elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                            currenttype="metin"
                        elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                            currenttype="metin"
                        elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                            currenttype="metin"
                        elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                            currenttype="metin"
                        else:#metin metin
                            return False
                        
                else:
                    return False
            return True 
        else:
            return False
#if you write a number inside of metin decide the type if not return false
def exctractnumber(numberinmetin):
    if typecheck(numberinmetin)=="metin":
        extractednumber=""
        for i in range(1,len(numberinmetin)-1):
            extractednumber+=numberinmetin[i]
        if typecheck(extractednumber)=="tam-sayı":
            return "tam-sayı"
        elif typecheck(extractednumber)=="reel-sayı":
            return "reel-sayı"
        else:
            return False
    else:
        return False
#if i need the extraced number just remove !
def usenumber(name):
    if exctractnumber(name)=="tam-sayı" or exctractnumber(name)=="reel-sayı":
        return name[1:len(name)-1]
#if number has 0 in the end
def canbeint(name):
    if typecheck(name)=="tam-sayı":
        return conversiontointeger(name)
    if typecheck(name)=="reel-sayı":
        seperated=name.split(",")
        new=""
        for i in seperated[1][::-1]:
            if i=="0":
                new+=""
            else:
                new+=i
        if len(new)==0:
            return conversiontointeger(seperated[0])   
    if typecheck(name)=="metin":
        if exctractnumber(name)=="tam-sayı":
            return conversiontointeger(name[1:len(name)-1:1])
        elif exctractnumber(name)=="reel-sayı":
            name=name[1:len(name)-1:1]
            seperated=name.split(",")
            new=""
            for i in seperated[1][::-1]:
                if i=="0":
                    new+=""
                else:
                    new+=i
            if len(new)==0:
                return conversiontointeger(seperated[0])             
        else:
            return False
    return False
#for multiplication
def tamreelyapma(name):
    new=""
    if typecheck(name)=="tam-sayı":
        new=name+",0"
        return new
#find the syntax errors
#if there is error occurs compile error
#if not return true
def compileerror(code):
    global output
    typenames={"tam-sayı":0,"reel-sayı":1,"metin":2}
    lines=code.splitlines()
    if lines[-1]=="":
        lines.pop(-1)
    lenofcode=len(lines)
    if not lines[0]=="programı başlat.":
        output="Compile error at line 1."
        return output
    for iteration in range(1,len(lines)-1):
        if handlingspaceinmetin(lines[iteration])==False:
            output= f"Compile error at line {iteration+1}.\n"
            return output
        wlist=handlingspaceinmetin(lines[iteration])
        if wlist[1]=="bir" and wlist[3]=="olsun." and len(wlist)==4:
            if varcheck(wlist[0])!="var":
                output= f"Compile error at line {iteration+1}.\n"
                return output
            if not wlist[2] in typenames:
                output=f"Compile error at line {iteration+1}.\n"
                return output
            varturu[wlist[0]]=wlist[2]
    for iteration in range(1,len(lines)-1):
        if handlingspaceinmetin(lines[iteration])==False:
            output= f"Compile error at line {iteration+1}.\n"
            return output
        wlist=handlingspaceinmetin(lines[iteration])
        if wlist[1]=="bir" and wlist[3]=="olsun." and len(wlist)==4:
            pass
        elif wlist[1]=="değeri" and wlist[-1]=="olsun." and len(wlist)>3:
            if not varcheck(wlist[0]):
                output=f"Compile error at line {iteration+1}.\n"
                return output   
            if not wlist[0] in varturu:
                output=f"Compile error at line {iteration+1}.\n"
                return output
            name=" ".join(wlist[2:len(wlist)-1])
            #print(name)
            if expr(name)==False:
                output= f"Compile error at line {iteration+1}.\n"
                return output
        elif wlist[-1]=="zıpla." and wlist[-2]=="satıra" and len(wlist)>2:
            expresion=wlist[:-2:1]
            if expresion[-1][-1]!=".":
                output= f"Compile error at line {iteration+1}.\n"
                return output
            if len(expresion)==1:
                expresion=expresion[0][:-1:1]
                if typecheck(expresion)=="var":
                    if expresion not in varturu:
                        output= f"Compile error at line {iteration+1}.\n"
                        return output
                elif canbeint(expresion)!=False:
                    if canbeint(expresion)>lenofcode:
                        output= f"Compile error at line {iteration+1}.\n"
                        return output
                else:
                    output= f"Compile error at line {iteration+1}.\n"
                    return output
            #now I'll consider the case where there is an operation, i should just check if the expression is valid
            else:
                expresion=(" ".join(expresion))[:-1:1]
                if expr(expresion)!=True:
                    output= f"Compile error at line {iteration+1}.\n"
                    return output
        elif wlist[-1]=="yazdır.":
            expres=" ".join(wlist[:-1:1])
            if expr(expres)!=True:
                output= f"Compile error at line {iteration+1}.\n"
                return output
        else:#if its not any of these statements
            output= f"Compile error at line {iteration+1}.\n"
            return output
    if not lines[len(lines)-1]=="programı bitir.":
        output=f"Compile error at line {len(lines)}.\n"
        return output
    return True
#if expr is a value
#do it with each pair
#if an error occurs return false
#if not return the result
def opvalue(name):
    lst=handlingspaceinmetin(name)
    currentresult=lst[0]
    currenttype=typecheck(lst[0])
    for i in range(0,len(lst)-1,2):
        left,opr,right=lst[i],lst[i+1],lst[i+2]
        if typecheck(currentresult) in valuel and typecheck(right) in valuel:
            if opr=="artı":
                if typecheck(currentresult)=="tam-sayı" and typecheck(right)=="tam-sayı":
                    currentresult=conversiontointeger(currentresult) + conversiontointeger(right)
                    if typecheck(integertotamsayı(currentresult))=="tam-sayı":
                        currentresult=integertotamsayı(currentresult)
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                    currentresult=((conversiontofloat(currentresult)*1000) + (conversiontofloat(right)*1000))/1000
                    if typecheck(floattoreelsayı(currentresult))=="reel-sayı":
                        currentresult=floattoreelsayı(currentresult)
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="reel-sayı":
                        currentresult=((conversiontofloat(currentresult)*1000) + (conversiontofloat(usenumber(right))*1000))/1000
                        if typecheck(floattoreelsayı(currentresult))=="reel-sayı":
                            currentresult=floattoreelsayı(currentresult)
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                    if exctractnumber(currentresult)=="reel-sayı":
                        currentresult=((conversiontofloat(usenumber(currentresult))*1000) + (conversiontofloat(right)*1000))/1000
                        if typecheck(floattoreelsayı(currentresult))=="reel-sayı":
                            currentresult=floattoreelsayı(currentresult)
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                    if exctractnumber(currentresult)=="tam-sayı":
                        currentresult=conversiontointeger(usenumber(currentresult)) + conversiontointeger(right)
                        if typecheck(integertotamsayı(currentresult))=="tam-sayı":
                            currentresult=integertotamsayı(currentresult)
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="tam-sayı":
                        currentresult=conversiontointeger(usenumber(right)) + conversiontointeger(currentresult)
                        if typecheck(integertotamsayı(currentresult))=="tam-sayı":
                            currentresult=integertotamsayı(currentresult)
                            currenttype=typecheck(currentresult)
                else:#metin metin
                    currentresult= "!"+currentresult[1:-1:1] + right[1:-1:1]+"!"
                    if typecheck(currentresult)=="metin":
                        currenttype=typecheck(currentresult)
                    else:
                        return False
            elif opr=="eksi":
                if typecheck(currentresult)=="tam-sayı" and typecheck(right)=="tam-sayı":
                    currentresult=conversiontointeger(currentresult) - conversiontointeger(right)
                    if typecheck(integertotamsayı(currentresult))=="tam-sayı":
                        currentresult=integertotamsayı(currentresult)
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                    currentresult=((conversiontofloat(currentresult)*1000) - (conversiontofloat(right)*1000))/1000
                    if typecheck(floattoreelsayı(currentresult))=="reel-sayı":
                        currentresult=floattoreelsayı(currentresult)
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="reel-sayı":
                        currentresult=((conversiontofloat(currentresult)*1000)- (conversiontofloat(usenumber(right))*1000))/1000
                        if typecheck(floattoreelsayı(currentresult))=="reel-sayı":
                            currentresult=floattoreelsayı(currentresult)
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                    if exctractnumber(currentresult)=="reel-sayı":
                        currentresult=((conversiontofloat(usenumber(currentresult))*1000) - (conversiontofloat(right)*1000))/1000
                        if typecheck(floattoreelsayı(currentresult))=="reel-sayı":
                            currentresult=floattoreelsayı(currentresult)
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                    if exctractnumber(currentresult)=="tam-sayı":
                        currentresult=conversiontointeger(usenumber(currentresult)) - conversiontointeger(right)
                        if typecheck(integertotamsayı(currentresult))=="tam-sayı":
                            currentresult=integertotamsayı(currentresult)
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="tam-sayı":
                        currentresult=conversiontointeger(usenumber(right)) - conversiontointeger(currentresult)
                        if typecheck(integertotamsayı(currentresult))=="tam-sayı":
                            currentresult=integertotamsayı(currentresult)
                            currenttype=typecheck(currentresult)
                else:#metin metin
                    currentresult="!"+subtractstr(currentresult[1:-1:1], right[1:-1:1])+"!"
                    if typecheck(currentresult)=="metin":
                        currenttype=typecheck(currentresult)                        
                    else:
                        return False
            elif opr=="çarp":
                if currenttype=="tam-sayı" and typecheck(right)=="tam-sayı":
                    currentresult=tamreelyapma(integertotamsayı(conversiontointeger(currentresult)* conversiontointeger(right)))
                    if typecheck(currentresult)=="reel-sayı":
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                    currentresult=floattoreelsayı(((conversiontofloat(currentresult)*1000)*(conversiontofloat(right)*1000))/(1000*1000))
                    if typecheck(currentresult)=="reel-sayı":
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="reel-sayı":
                        currentresult=floattoreelsayı(((conversiontofloat(currentresult)*1000)*(conversiontofloat(usenumber(right))*1000))/(1000*1000))
                        if typecheck(currentresult)=="reel-sayı":
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                    else:
                        return False
                elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                    if exctractnumber(currentresult)=="reel-sayı":
                        currentresult=floattoreelsayı(((conversiontofloat(usenumber(currentresult))*1000)*(conversiontofloat(right)*1000))/(1000*1000))
                        if typecheck(currentresult)=="reel-sayı":
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                    else:
                        return False
                elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                        currentresult=conversiontointeger(right)*currentresult
                        if typecheck(currentresult)=="metin":
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                        currentresult=conversiontointeger(currentresult)*right
                        if typecheck(currentresult)=="metin":
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                else:#metin metin
                    return False
            else:#bölü
                if currenttype=="tam-sayı" and typecheck(right)=="tam-sayı":
                    currentresult=floattoreelsayı((conversiontointeger(currentresult)*1000)/(conversiontointeger(right)*1000))
                    if typecheck(currentresult)=="reel-sayı":
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="reel-sayı":
                    currentresult=floattoreelsayı((conversiontofloat(currentresult)*1000)/(conversiontofloat(right)*1000))
                    if typecheck(currentresult)=="reel-sayı":
                        currenttype=typecheck(currentresult)
                    else:
                        return False
                elif currenttype=="reel-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="reel-sayı":
                        currentresult=floattoreelsayı((conversiontofloat(currentresult)*1000)/(conversiontofloat(usenumber(right))*1000))
                        if typecheck(currentresult)=="reel-sayı":
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                    else:
                        return False
                elif currenttype=="metin" and typecheck(right)=="reel-sayı":
                    if exctractnumber(currentresult)=="reel-sayı":
                        currentresult=floattoreelsayı((conversiontofloat(usenumber(currentresult))*1000)/(conversiontofloat(right)*1000))
                        if typecheck(currentresult)=="reel-sayı":
                            currenttype=typecheck(currentresult)
                        else:
                            return False
                    else:
                        return False
                elif currenttype=="metin" and typecheck(right)=="tam-sayı":
                    if exctractnumber(currentresult)=="tam-sayı":
                        currentresult=tamreelyapma(integertotamsayı((conversiontointeger(usenumber(currentresult)*1000))/(conversiontointeger(right)*1000)))      
                        if typecheck(currentresult)=="reel-sayı":
                            currenttype==typecheck(currentresult)
                        else:
                            return False
                    else:
                        return False
                elif currenttype=="tam-sayı" and typecheck(right)=="metin":
                    if exctractnumber(right)=="tam-sayı":
                        currentresult=tamreelyapma(integertotamsayı((conversiontointeger(usenumber(right)*1000))/(conversiontointeger(currentresult)*1000)))   
                        if typecheck(currentresult)=="reel-sayı":
                            currenttype==typecheck(currentresult)
                        else:
                            return False
                    else:
                        return False
                else:#metin metin
                    return False
        else:
            return False
    return currentresult
#if var 
# first check if theyre valid
#then use their actual values
#send them to the opvalue function
#return the result
def opvar(name):
    lst=handlingspaceinmetin(name)
    currentresult=vardct.get(lst[0], None)
    #currenttype=typecheck(lst[0])
    for i in range(0,len(lst)-1,2):
        left,opr,right=lst[i],lst[i+1],lst[i+2]
        if typecheck(left)=="var" and opcheck(opr)==True and typecheck(right)=="var":
            if (left in typeofvariable) and (right in typeofvariable):
                if (left in vardct) and (right in vardct):
                    if (typecheck(vardct[left])==typeofvariable[left]) and (typecheck(vardct[right])==typeofvariable[right]):
                        right=vardct[right]
                        name=currentresult+" " + opr+" "+right
                        if opvalue(name)!=False:
                            currentresult=opvalue(name)
                        else:
                            return False
                            #currenttype=typecheck(currentresult)
                    else:
                        return False
                else:
                    return False
            else: 
                return False
        else:
            return False
    return currentresult
#comnbine two operations
def op(name):
    if opvalue(name)!=False:
        return opvalue(name)
    elif opvar(name)!=False:
        return opvar(name)
    else:
        return False
#check if the zıpla is valid
#if not return false
#else return the integer version of the expresion
def zıplaexpression(expression):
    if len(expression)==1:
        expression=expression[-1][:-1:1]
        if typecheck(expression[0])=="var":
            if (expression[0] not in vardct) and (expression[0] not in typeofvariable):
                return False
            if canbeint(vardct[expression[0]])==False:
                return False
            else:
                return canbeint(vardct[expression[0]])
        else:
            if canbeint(expression[0])==False:
                return False
            else:
                return canbeint(expression[0])
    else:
        expression=" ".join(expression)
        expression=expression[:-1:1]
        if op(expression)==False:
            return False
        else:
            if canbeint(op(expression))==False:
                return False
            else:
                return canbeint(op(expression))
#if valid return the expressiom
#if not return false
def yazdırexpression(expression):
    if len(expression)==1:
        if typecheck(expression[0])=="var":
            if (expression[0] not in vardct) and (expression[0] not in typeofvariable):
                return False
            else:
                return vardct[expression[0]]
        else:
            if typecheck(expression[0])=="metin":
                return (expression[0])[1:-1:1]
            elif typecheck(expression[0])=="reel-sayı":
                return expression[0]
            else:
                return expression[0]
    else:
        expression=" ".join(expression)
        if op(expression)==False:
            return False
        return op(expression) 
#if the execution is valid
#do it by the commands if yazdır add it to the output
#if zıpla jump to the valid line
#if an error occurs immeadieatly add it to the output and return output
def executeandrte(code):
    global output
    lines=code.splitlines()
    lenofcode=len(lines)
    iteration=1
    while iteration<lenofcode-1:
        line=lines[iteration]
        wlist=handlingspaceinmetin(line)
        if wlist[1]=="bir" and wlist[3]=="olsun." and len(wlist)==4:
            typeofvariable[wlist[0]]=wlist[2]
        elif wlist[1]=="değeri" and wlist[-1]=="olsun.":
            if wlist[0] not in typeofvariable:
                if output!="":
                    output=f"Runtime error at line {iteration+1}.\n"
                    return output
                else:
                    output=f"Runtime error at line {iteration+1}.\n"
                    return output
            ifade=" ".join(wlist[2:-1:1])
            if len(ifade)>1:
                if op(ifade)!=False:
                    vardct[wlist[0]]=op(ifade)
                    if typecheck(vardct[wlist[0]])!=typeofvariable[wlist[0]]:
                        if output!="":
                            output=f"Runtime error at line {iteration+1}.\n"
                            return output
                        else:
                            output=f"Runtime error at line {iteration+1}.\n"
                            return output
                elif output!="":
                    output+=f"Runtime error at line {iteration+1}.\n"
                    return output
                else:
                    output=f"Runtime error at line {iteration+1}.\n"
                    return output 
            else:
                vardct[wlist[0]]=ifade
                if typecheck(vardct[wlist[0]])!=typeofvariable[wlist[0]]:
                    if output!="":
                        output=f"Runtime error at line {iteration+1}.\n"
                        return output
                    else:
                        output=f"Runtime error at line {iteration+1}.\n"
                        return output                      
        elif wlist[-1]=="zıpla." and wlist[-2]=="satıra":
            expresion=wlist[:-2:1]
            if zıplaexpression(expresion)==False:
                if output!="":
                    output+=f"Runtime error at line {iteration+1}.\n"
                    return output
                else:
                    output=f"Runtime error at line {iteration+1}.\n"
                    return output
            iteration=zıplaexpression(expresion)-2
        else:
            expresion=wlist[:-1:1]
            if yazdırexpression(expresion)==False:
                if output!="":
                    output+=f"Runtime error at line {iteration+1}.\n"
                    return output
                else:
                    output=f"Runtime error at line {iteration+1}.\n"
                    return output
            else:
                output=output+ (yazdırexpression(expresion))+"\n"
        iteration+=1
    return output
def your_function(code):
    global output
    #i will write the text lowercase to make case insensitive
    typeofvariable={}
    vardct={}
    code=lowerf(code)
    lines=code.splitlines()
    if compileerror(code)!=True:
        return output     
    executeandrte(code)
def main():
    # DO NOT CHANGE
    global output
    handle = open('input25.tup')
    code = handle.read()
    handle.close()

    your_function(code)

    # DO NOT CHANGE
    handle = open('output.txt','w')
    handle.write(output)
    handle.close()

main()