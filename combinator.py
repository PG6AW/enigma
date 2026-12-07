# This single tool adds a very small deal of protection by randomizing the placement of each character.
# Please note that it's highly effectively predictable! Do not expect much from this simple tool.

def indcrypt():
    global chars,accuracy,ask_,frequency,chars_s
    try:
        frequency+=1
    except NameError:
        chars=input("Enter text to scramble: ")
        ask_=input("Encrypt or Decrypt? e/d -->: ").lower()
        if "".join(list(set(list(chars))))=="~":
            if ask_=="e":
                return f"There's no point in encrypting '{chars}' !!!"
            if ask_=="d":
                return "~"*(len(chars)//4+1)
        if ask_=="e":
            chars+="~"*4*len(chars)
        chars_s=chars
        print()
        accuracy=2
#        ask_="e"
#        accuracy=int(input("Specify the scramble accuracy: "))
        frequency=1
        if ask_=="d":
            chars=chars[1:len(chars)-1][::-1]
    if ask_=="d":
        chars=chars[::-1]
    chars_=chars
    chars=list(chars)
    _chars_=list()
    length=len(chars)
    c=len(chars)//(accuracy*2)
    if length>5:
        c+=1
    if length==1:
        return chars_
    if length>=2 and length<4 and accuracy<3:
        return chars_[::-1]
    if accuracy>=3 and accuracy==length-1:
        return chars_[length-1]+chars_[1:length-1]+chars_[0]
    if length<=accuracy:
        return chars_
    if c>=1:
        while c!=0:
            try:
                chars.remove(chars_[accuracy])
                chars.remove(chars_[0])
                chars.insert(0,chars_[accuracy])
                chars.insert(accuracy,chars_[0])
                chars_=chars_[accuracy+1:]
                _chars_+=chars[:accuracy+1]
                chars=chars[accuracy+1:]
                c-=1
            except IndexError:
                chars_s+="~~~~"
                chars=chars_s
                frequency-=1
                return indcrypt()
        if length>len(_chars_):
            _chars_+=chars
    if ask_=="e":
        output_="".join(_chars_)[::-1]
        if frequency<2:
            chars=output_
            chars=chars[:len(chars)*84//100]+("~"*7)+chars[len(chars)*84//100:]
            chars=chars[:len(chars)*90//100]+("~"*4)+chars[len(chars)*90//100:]
            chars=chars[:len(chars)*93//100]+("~"*5)+chars[len(chars)*93//100:]
            chars=chars[:len(chars)*97//100]+("~"*6)+chars[len(chars)*97//100:]
            output_=f"[{indcrypt()[::-1]}]"
            del frequency
    else:
        output_="".join(_chars_)
        if frequency<2:
            chars=output_
            chars=chars[:(len(chars)-6)*97//100]+chars[((len(chars)-6)*97//100)+6:]
            chars=chars[:(len(chars)-5)*93//100]+chars[((len(chars)-5)*93//100)+5:]
            chars=chars[:(len(chars)-4)*90//100]+chars[((len(chars)-4)*90//100)+4:]
            chars=chars[:(len(chars)-7)*84//100]+chars[((len(chars)-7)*84//100)+7:]
            output_=indcrypt()
            if "~" in output_:
                left_,right_=0,0
                while (output_[0]=="~" or output_[len(output_)-1]=="~"):
                    if output_[0]=="~":
                        output_=output_[1:]
                        left_+=1
                    if output_[len(output_)-1]=="~":
                        output_=output_[:len(output_)-1]
                        right_+=1
                if (left_+right_%4)>0:
                    output_+=(right_%4)*"~"
                    if left_<4:
                        output_=left_*"~"+output_
            del frequency
    return output_

print(indcrypt()) #run and input a pre-created scramble to execute your combo choice or vice versa
