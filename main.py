import random, os, math

pools = {"a-z":"qwertyuiopasdfghjklzxcvbnm","A-Z":"QWERTYUIOPASDFGHJKLZXCVBNM","num":"1234567890","special":"!@#$%^&*()_+-=~`,./<>?:;}{[]|\\' "}
pools["special"] += '"'
pools["all_chars"] = pools["a-z"] + pools["A-Z"] + pools["num"] + pools["special"]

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
    while True:
        i = input("> ").lower()

        if i.startswith(("g","generate")):
            parts = i.split(" ")
            if len(parts) == 1:
                print("\n".join(gen_password(v_length,v_pool,v_qty,v_lpm)))
            elif len(parts) == 2:
                try:
                    print("\n".join(gen_password(int(parts[1]),v_pool,v_qty,v_lpm)))
                except ValueError:
                    print("non int input val.")
            elif len(parts) == 3:
                if parts[1] in ["*","_"]:
                    parts[1] = str(v_length)
                try:
                    print("\n".join(gen_password(int(parts[1]),pools.get(parts[2],parts[2]),v_qty,v_lpm)))
                except ValueError:
                    print("non int input val.")
            elif len(parts) == 4:
                if parts[1] in ["*","_"]:
                    parts[1] = str(v_length)
                if parts[2] in ["*","_"]:
                    parts[2] = str(v_pool)
                try:
                    print("\n".join(gen_password(int(parts[1]),pools.get(parts[2],parts[2]),int(parts[3]),v_lpm)))
                except ValueError:
                    print("non int input val.")
            elif len(parts) == 5:
                if parts[1] in ["*","_"]:
                    parts[1] = str(v_length)
                if parts[2] in ["*","_"]:
                    parts[2] = str(v_pool)
                if parts[3] in ["*","_"]:
                    parts[3] = str(v_qty)
                try:
                    print("\n".join(gen_password(int(parts[1]),pools.get(parts[2],parts[2]),int(parts[3]),int(parts[4]))))
                except ValueError:
                    print("non int input val.")
            else:
                print("invalid use of generate.")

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
[ c / cls / clear ] - clears the screen.
[ ? / h / help ] - shows this help menu.
            """)
        

if __name__ == "__main__":
    repl()
    # eventually add cli logic...