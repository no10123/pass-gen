import random, os, math, pyperclip

pools = {"a-z":"qwertyuiopasdfghjklzxcvbnm","A-Z":"QWERTYUIOPASDFGHJKLZXCVBNM","num":"1234567890","special":"!@#$%^&*()_+-=~`,./<>?:;}{[]|\\' "}
pools["special"] += '"'
pools["all_chars"] = pools["a-z"] + pools["A-Z"] + pools["num"] + pools["special"]

def copy(n:str) -> None:
    pyperclip.copy(n)

def gen_password(length:int|list[int], pool:list[str]|str|None=None, qty:int|None = None, lpm:int=0) -> list[str]:
    p = ""
    if pool is None:
        pool = pools["all_chars"]

    if qty is None:
        qty = 1
        if isinstance(length,list):
            qty = len(length)

    out = [""] * qty
    for i in range(qty):
        if isinstance(length,list):
            l = length[i]
        else:
            l = length
        l += random.randint(-lpm,lpm)
        p = ""
        for _ in range(l):
            p += pool[random.randint(0,len(pool) - 1)]
        out[i] = str(p)
    
    return out

def pass_strength(password:str) -> float:
    l = len(password)
    pl = len(set(list(password)))
    return math.log(pl ** l, 2)

def repl():
    v_length = 15
    v_pool = pools["all_chars"]
    v_qty = 1
    v_lpm = 0
    last_pass = None
    while True:
        i = input("> ")

        if i.startswith(("g","generate")):
            parts = ["",str(v_length),str(v_pool),str(v_qty),str(v_lpm)]
            p = i.split(" ")
            parts = [(p[j] if j < len(p) else parts[j]) for j in range(len(parts))]
            if parts[1] in ["*","_"]:
                parts[1] = str(v_length)
            if parts[2] in ["*","_"]:
                parts[2] = str(v_pool)
            if parts[3] in ["*","_"]:
                parts[3] = str(v_qty)
            try:
                paswd = gen_password(int(parts[1]),pools.get(parts[2],parts[2]),int(parts[3]),int(parts[4]))
                print("\n".join(paswd))
                last_pass = paswd
            except ValueError:
                print("non int input val.")

        elif i.startswith(("l","length")):
            parts = i.split(" ")
            try:
                v_length = int(parts[-1])
            except ValueError:
                print("not a valid cmd... ")

        elif i.startswith(("p","pool")):
            parts = i.split(" ")[1:]
            v_pool = ""
            for j in parts:
                v_pool += pools.get(j,"") 
            
            if len(v_pool) == 0 and len(parts) == 1:
                v_pool = parts[0]

        elif i.startswith(("q","qty","quantity")):
            parts = i.split(" ")[1:]
            try:
                v_qty = int(parts[0])
            except ValueError:
                print("not int input")

        elif i.startswith(("s","strength")):
            parts = i.split(" ")[1:]
            print(f"password strength is: {pass_strength(parts[0])}")

        elif i.startswith(("C","coppy")):
            parts = i.split(" ")
            if not (last_pass is None):
                if len(last_pass) == 1:
                    copy(last_pass[0])
                elif len(parts) > 1:
                    try:
                        copy("\n".join([last_pass[int(parts[j + 1])] for j in range(len(parts) - 1)]))
                    except ValueError:
                        print("must use int's for copy indexing.")
                else:
                    copy("\n".join(last_pass))
            else:
                print("no password to copy. run g to generate one.")

        elif i.startswith(("c","cls","clear")):
            os.system("cls")

        elif i.startswith(("?","h","help")):
            print("""
--- help menu ---
cmds (how to run - parts - what it does):
[g / generate ] [ / int ] [ / str ] [ / int ] [ / int ] - 
    generates a password (w/ a set length and/or pool and/or qty an/or length varriance) (use * or _ for default value.).
[ l / length ] [ int ] - sets the new default length for passwords.
[ p / pool ] [ str ] - sets the pool of chars to the str or a premade pack [a-z, nums, special].
[ q / qty / qauntity ] [ int ] - sets the ammount of passwords gened by generate. 
[ s / strength ] [ str ] - shows the numerical strength of a password.
[ C / coppy ] [ int ] ... - coppies the last generated password, or if it was multiple all of them or spciffic index's
[ c / cls / clear ] - clears the screen.
[ ? / h / help ] - shows this help menu.
            """)
        

if __name__ == "__main__":
    repl()
    # eventually add cli logic...