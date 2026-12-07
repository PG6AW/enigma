# Try and see for yourself, this grand work is more than just a simple enigma machine!
# This one allows you to even inject decoy characters into the output.

def key_gen():
    import random
#    a=['у', 'У', 'к', 'К', 'е', 'Е', 'ё', 'Ё', 'Н', 'З', 'х', 'Х', 'а', 'Х', 'В', 'а', 'А', 'р', 'Р', 'о', 'О', 'с', 'С', 'М', 'Т', 'Ẁ', 'ب', 'Ш', 'Ń', 'ĥ', '+', 'ű', '¼', 'ọ', 'ㅃ', ';', 'ḥ', '≈', 'K', 'Ě', 'ㅈ', '[', '■', 'ì', 'و', 'ш', 'ɣ', 'ň', 'k', 'ţ', 'ü', '{', 'ṣ', 'ė', '⁶', 'Ņ', 'م', '﷼', 'ṅ', ',', '«', 'ĺ', 'ㅅ', '<', 'غ', '»', 'L', 'Ë', 'ẃ', 'Ĝ', 'ķ', 'ط', 'з', 'l', 'ť', 'ĉ', 'ë', 'ㄷ', '|', 'û', 'ㅗ', 'Ṛ', '⅗', '『', 'ª', '!', '⅚', 'ļ', '1', 'м', 'Щ', 'Ê', 'A', 'Q', 'ẅ', 'ê', 'a', 'ź', 'Ю', 'خ', 'ú', 'q', 'چ', 'ƴ', 'ㅉ', 'Л', 'ŷ', 'ț', 'ě', 'щ', 'ŉ', '*', 'ㅜ', '¡', ':', '⁷', '⅜', '±', 'J', 'ю', 'َ', 'Z', 'Ñ', 'ㅎ', 'j', 'á', 'z', 'л', 'ż', 'ñ', 'Ļ', 'ĝ', '/', '?', '°', 'ṛ', 'O', 'Ē', 'ژ', '_', 'ď', 'Ƙ', '‽', 'ś', '』', 'o', '◆', 'à', 'ㅛ', 'Ľ', 'н', 'ð', 'ụ', '⅛', '〔', 'ㅠ', '—', 'ㄲ', '≠', 'Ẹ', 'Ǧ', 'в', ' ', 'ز', 'Ĕ', 'į', 'د', '¿', 'Я', 'Д', '0', 'Ż', 'ک', '@', 'ß', 'ŝ', 'P', 'ā', 'ï', '₩', '`', 'ÿ', '⅝', 'p', 'Ć', 'Ĵ', 'ŏ', 'ُ', 'ش', 'я', 'д', 'ㄴ', 'ㅏ', '%', '☆', '¾', 'Ž', '5', 'ء', 'ㅔ', 'E', '⅔', '–', 'U', 'î', 'e', 'Ц', 'ئ', 'ɲ', 'ɔ', 'þ', 'ů', 'Г', 'Ŕ', 'ē', 'u', 'Ɲ', 'ف', 'Ł', '¥', '€', 'ㅁ', '>', '〕', 'N', 'ц', 'ن', 'ņ', 'س', '^', 'г', 'Ŵ', 'И', 'Ę', 'Ə', '₽', '♡', '≡', 'n', 'å', 'ی', '~', '⁴', 'õ', 'ㅆ', 'š', 'ㄸ', 'ㅓ', '《', '⅓', '¤', '#', 'ظ', 'и', 'ɓ', 'گ', 'œ', '3', 'ẁ', 'ć', 'Ɛ', 'C', 'ĵ', 'ص', 'Ɓ', 'S', 'ä', 'c', 'ô', 's', 'ㅕ', 'Ъ', 'ت', 'Ẃ', '⅕', 'Ř', 'ų', '□', '$', 'Č', 'ا', 'Ч', '£', 'ư', 'ŕ', '⅘', '●', '4', 'ơ', '³', 'D', 'ㅊ', '⁸', 'T', 'Ŋ', 'ъ', 'd', 'ã', 't', 'ó', 'Ň', 'ه', 'ج', 'ч', 'Ь', 'Й', 'ŵ', 'ę', 'Ẅ', ')', '⁵', '9', 'ㅇ', '²', 'Ğ', 'ㄹ', 'I', '٪', '♧', 'Y', 'ㅌ', '》', 'i', 'ŧ', 'â', 'ь', 'ǰ', 'й', 'ع', 'Ĺ', 'y', 'ò', 'ľ', '"', '¹', '2', 'É', 'ث', 'Ы', 'B', 'ī', 'ř', 'ə', '」', 'R', 'é', 'č', 'b', '⅙', 'ḍ', 'ù', 'r', '【', 'ỳ', '‰', '⁹', 'ㅋ', '⅞', 'ً', 'ذ', 'ы', "'", 'ŋ', 'Ź', '7', 'È', 'G', 'ح', '•', 'W', 'پ', 'ž', 'è', 'g', 'ø', 'Ģ', 'w', 'آ', 'ğ', '؟', 'П', 'ِ', 'ū', 'ƙ', ' ', '(', 'ō', '§', 'э', '◇', '8', '·', 'ㅐ', 'H', 'Ç', '⁰', 'X', 'ł', '×', 'т', 'ق', 'Ĥ', 'h', 'п', 'Ф', 'ẹ', 'ǧ', 'ç', 'x', '÷', 'Ḥ', 'Б', 'ŭ', 'đ', 'ṭ', '№', '-', '=', 'Ж', 'Ė', 'M', 'ń', 'ş', 'ل', 'ă', 'ф', ']', 'ㄱ', 'Ṅ', 'm', 'б', 'æ', 'ر', 'ı', '}', 'ö', 'ⁿ', '♤', '○', 'ж', 'ض', 'Ķ', 'Ĉ', 'ģ', '&', 'ị', '½', '6', 'ą', 'F', 'ّ', 'ő', 'V', '⅖', 'í', '★', 'f', 'ý', 'v', 'ㅑ']
    a=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"," ","1","2","3","4","5","6","7","8","9","0","+","×","÷","=","/","_","<",">","[","]","!","@","#","$","%","^","&","*","(",")","-","'",'"',":",";",",","?","`","~","|","{","}","€","£","₽","¥","₩","¡","¿","《","》","☆","¤","°","•","○","●","□","■","♤","♡","◇","♧","ŵ","ẁ","ẃ","ẅ","ę","ě","ə","ẹ","è","é","ê","ë","ē","ė","ŕ","ř","ṛ","þ","ť","ŧ","ț","ţ","ṭ","ƴ","ŷ","ỳ","ý","ÿ","ụ","ư","ų","ű","ů","ŭ","ū","ü","û","ú","ù","ı","ị","į","ī","ï","î","í","ì","ọ","ơ","ɔ","œ","ő","ŏ","ō","ø","ö","õ","ô","ó","ò","æ","ā","ă","ą","ª","à","á","â","ã","ä","å","ß","§","ś","ŝ","š","ş","ṣ","ð","ď","đ","ḍ","ĝ","ģ","ğ","ɣ","ǧ","ḥ","ĥ","ĵ","ǰ","ƙ","ķ","·","ł","ľ","ļ","ĺ","ź","ż","ž","ç","ć","ĉ","č","ɓ","ñ","ń","ņ","ň","ŉ","ŋ","ɲ","ṅ","Ŵ","Ẁ","Ẃ","Ẅ","Ę","Ě","Ĕ","Ə","Ɛ","Ẹ","È","É","Ê","Ê","Ë","Ē","Ė","Ŕ","Ř","Ṛ","Ĝ","Ģ","Ğ","Ǧ","Ḥ","Ĥ","Ĵ","Ƙ","Ķ","Ł","Ľ","Ļ","Ĺ","Ź","Ż","Ž","Ç","Ć","Ĉ","Č","Ɓ","Ṅ","Ɲ","Ŋ","Ň","Ņ","Ń","Ñ","№","±","≈","≠","≡"]
    b=[]
    indc=1
    rndmz=[1,3,5,7,9,11]
    for i in list(set(a))[::-1]:
        b.insert(indc,i)
        if indc!=0:
            indc-=1
            b=b[::-1]
#            a.insert(random.choice([1,15,16,17])**(random.choice([1,2])),i)
        else:
            indc+=random.choice(rndmz)
#            a.insert(random.choice([0,len(a)//2,len(a)-1]),i)
    A=list(set(list(set(a))))[::-1]
    B=b[::-1]
    keytionary=dict()
    for i in range(282): #457 #282
        keytionary={**keytionary,**{A[i]:B[i]}}
    for i in range(len(keytionary)):
        if keytionary[list(keytionary.keys())[i]]==keytionary[list(keytionary.values())[i]]:
            keytionary=key_gen()
            break
    return str(keytionary)

def multi_layer_crypt(ask_=input("Enter 'e' for ENCRYPT or 'd' for DECRYPT: ").lower()):
    print()
    import random
    if ask_!="e" and ask_!="d":
        return "Invalid Input!"
    digest_=input(f"Enter the whole text to {ask_.upper()}ncrypt: ")
    print()
    digest="《!NOTHING HAPPENED!》"
    if ask_=="e":
        ask_=input("input A for automatic; input M for manual: (whether you have copied the auto-guide string already or you know what you're really doing!) -->: ").upper()
        print()
        if ask_=="A":
            layers_=int(input("How many layers to encrypt? You need different keys for each layer: "))
            layers__=layers_
            print()
            while layers_!=0:
                keys_=input("Enter the key: ")
                print()
                keyz=dict()
                count_=2
                for i in range(282): #457
                    keyz={**keyz,**{keys_[count_]:keys_[count_+5]}}
                    count_+=10
                astring=input("Please input the auto-guide string you had just copied (start from the last string if you have more than one, in a descending order corresponding to its key pair) -->: ")
                print()
                decoy1_=int(astring[astring.index(">")+1:astring.index("D")])
                astring=astring[astring.index("d")+1:]
                astring=astring[astring.index("d")+1:]
                decoy2_=int(astring[:astring.index("-")])
                astring=astring[astring.index(str(decoy2_)[0])+len(str(decoy2_)):]
                times_=int(astring[astring.index(">")+1:astring.index("T")])
                print(f"Make sure you save the keys, noting their order of usage, and COPY THE FOLLOWING MAP: \n\n---Layer{layers__-(layers_-1)}--->{decoy1_}Decoyed--->Decoyed{decoy2_}--->{times_}Times Key{layers__-(layers_-1)} used---\n\n")
                decoy_=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"," ","1","2","3","4","5","6","7","8","9","0","+","×","÷","=","/","_","<",">","[","]","!","@","#","$","%","^","&","*","(",")","-","'",'"',":",";",",","?"]
                if decoy1_>0:
                    digest_=digest_[::-1]
                for i in range(decoy1_):
                    digest_=digest_+random.choice(decoy_)
                if decoy1_>0:
                    digest_=digest_[::-1]
                for i in range(decoy2_):
                    digest_=digest_+random.choice(decoy_)
                for i in range(times_):
                    digest=""
                    for i in digest_:
                        digest+=keyz[i]
                    digest_=digest
                layers_-=1
        if ask_=="M":
            layers_=int(input("How many layers to encrypt? You need different keys for each layer: "))
            layers__=layers_
            print()
            while layers_!=0:
                keys_=input("Enter the key: ")
                print()
                keyz=dict()
                count_=2
                for i in range(282): #457
                    keyz={**keyz,**{keys_[count_]:keys_[count_+5]}}
                    count_+=10
                decoy1_=int(input("How many decoy characters to add at the beginning of the hash? :"))
                print()
                decoy2_=int(input("How many decoy characters to add at the end of the hash? :"))
                print()
                times_=int(input("How many times to use a single key for encryption? :"))
                print()
                print(f"Make sure you save the keys, noting their order of usage, and COPY THE FOLLOWING MAP: \n\n---Layer{layers__-(layers_-1)}--->{decoy1_}Decoyed--->Decoyed{decoy2_}--->{times_}Times Key{layers__-(layers_-1)} used---\n\n")
                decoy_=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"," ","1","2","3","4","5","6","7","8","9","0","+","×","÷","=","/","_","<",">","[","]","!","@","#","$","%","^","&","*","(",")","-","'",'"',":",";",",","?"]
                if decoy1_>0:
                    digest_=digest_[::-1]
                for i in range(decoy1_):
                    digest_=digest_+random.choice(decoy_)
                if decoy1_>0:
                    digest_=digest_[::-1]
                for i in range(decoy2_):
                    digest_=digest_+random.choice(decoy_)
                for i in range(times_):
                    digest=""
                    for i in digest_:
                        digest+=keyz[i]
                    digest_=digest
                layers_-=1
    if ask_=="d":
        ask_=input("input A for automatic; input M for manual: (whether you have copied the auto-guide string already or you know what you're really doing!) -->: ").upper()
        print()
        if ask_=="A":
            layers_=int(input("How many layers to decrypt? You need different keys for each layer: "))
            print()
            while layers_!=0:
                astring=input("Please input the auto-guide string you had just copied (start from the last string if you have more than one, in a descending order corresponding to its key pair) -->: ")
                print()
                decoy1_=int(astring[astring.index(">")+1:astring.index("D")])
                astring=astring[astring.index("d")+1:]
                astring=astring[astring.index("d")+1:]
                decoy2_=int(astring[:astring.index("-")])
                astring=astring[astring.index(str(decoy2_)[0])+len(str(decoy2_)):]
                times_=int(astring[astring.index(">")+1:astring.index("T")])
                digest_=digest_[decoy1_:len(digest_)-decoy2_]
                keys_=input("Enter the key: (input keys in reverse order when decrypting! e.g. if you had used 2 keys, enter the second one first) ->: ")
                print()
                keyz_=dict()
                count_=2
                for i in range(282): #457
                    keyz_={**keyz_,**{keys_[count_]:keys_[count_+5]}}
                    count_+=10
                keyz=dict()
                for i in range(len(keyz_)):
                    keyz[list(keyz_.values())[i]]=list(keyz_.keys())[i]
                for i in range(times_):
                    digest=""
                    for i in digest_:
                        digest+=keyz[i]
                    digest_=digest
                layers_-=1
        if ask_=="M":
            layers_=int(input("How many layers to decrypt? You need different keys for each layer: "))
            print()
            while layers_!=0:
                decoy1_=int(input("How many decoy characters does the hash contain at the beginning? :"))
                print()
                decoy2_=int(input("How many decoy characters does the hash contain at its end? :"))
                print()
                times_=int(input("How many times to use a single key for decryption? :"))
                print()
                digest_=digest_[decoy1_:len(digest_)-decoy2_]
                keys_=input("Enter the key: (input keys in reverse order when decrypting! e.g. if you had used 2 keys, enter the second one first) ->: ")
                print()
                keyz_=dict()
                count_=2
                for i in range(282): #457
                    keyz_={**keyz_,**{keys_[count_]:keys_[count_+5]}}
                    count_+=10
                keyz=dict()
                for i in range(len(keyz_)):
                    keyz[list(keyz_.values())[i]]=list(keyz_.keys())[i]
                for i in range(times_):
                    digest=""
                    for i in digest_:
                        digest+=keyz[i]
                    digest_=digest
                layers_-=1
    print()
    return digest

print(multi_layer_crypt()) #run and enjoy
# Just make sure to export the auto-guide string in case you use the decoy!
