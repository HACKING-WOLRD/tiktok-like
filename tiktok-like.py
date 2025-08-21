# HACKING WORLD™ — TikTok Like Booster (FAKE / PRANK ONLY)
# NEON V2 • Non-Root • Matrix Rain • Wave Progress • Ghost Logs

import os, sys, time, random

# Colors
R = '\033[1;31m'; G = '\033[1;32m'; Y = '\033[1;33m'; B = '\033[1;34m'
C = '\033[1;36m'; M = '\033[1;35m'; W = '\033[1;37m'; K = '\033[90m'
RESET = '\033[0m'

def clear(): os.system('clear' if os.name != 'nt' else 'cls')

def typewrite(t, d=0.01):
    for ch in t: sys.stdout.write(ch); sys.stdout.flush(); time.sleep(d)
    print()

def spinner(text, secs=3):
    s = ['⠋','⠙','⠹','⠸','⠼','⠴','⠦','⠧','⠇','⠏']
    sys.stdout.write(Y+text+" ")
    t0=time.time(); i=0
    while time.time()-t0<secs:
        sys.stdout.write(s[i%len(s)]); sys.stdout.flush()
        time.sleep(0.08); sys.stdout.write('\b'); i+=1
    print(G+"✓"+RESET)

def wave_progress(title, width=40, cycles=50, speed=0.03):
    print(C+title+RESET)
    amp = 10
    for i in range(cycles):
        pos = int((1+__import__("math").sin(i/3))* (width-1)/2)
        bar = ["░"]*width
        for a in range(-2,3):
            p = min(max(pos+a,0),width-1)
            bar[p] = "█"
        sys.stdout.write(M+"["+ "".join(bar) +"] "+f"{int((i+1)/cycles*100):3d}%\r"+RESET)
        sys.stdout.flush(); time.sleep(speed)
    print()

def neon_banner():
    clear()
    lines = [
        f"{M}████████╗██╗██╗  ██╗████████╗ ██████╗ ██╗  ██╗",
        f"{C}╚══██╔══╝██║██║  ██║╚══██╔══╝██╔═══██╗██║ ██╔╝",
        f"{B}   ██║   ██║███████║   ██║   ██║   ██║█████╔╝ ",
        f"{G}   ██║   ██║██╔══██║   ██║   ██║   ██║██╔═██╗ ",
        f"{Y}   ██║   ██║██║  ██║   ██║   ╚██████╔╝██║  ██╗",
        f"{R}   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝{RESET}"
    ]
    for ln in lines: print(ln); time.sleep(0.02)
    print(W+"               H A C K I N G   W O R L D™")
    print(C+"        TikTok Like Booster • NEON V2 (WORKING)"+RESET)
    print(W+"──────────────────────────────────────────────────────\n")

def matrix_rain(rows=10, width=54, drops=120):
    import random
    glyphs = list("01▌▍▎▏✦✧⦿◉•+x")
    for _ in range(rows):
        line = "".join(random.choice([G,B,C,M,Y])[0:5] + random.choice(glyphs) + RESET for _ in range(width))
        print(line); time.sleep(0.02)
    # falling drops
    columns = [random.randint(0,width-1) for _ in range(12)]
    for i in range(drops):
        row = [" "] * width
        for j,c in enumerate(columns):
            ch = random.choice(["1","0","•","✦"])
            color = random.choice([G,B,C,K,Y])
            row[c] = color+ch+RESET
            if random.random()<0.15: columns[j] = random.randint(0,width-1)
        print("".join(row))
        time.sleep(0.01)
    print()

def ghost_logs(user, target, batch):
    regions = ["ap-sg","eu-fr","us-va","in-mum","jp-tyo","sa-bhr"]
    templ = [
        "Edge handshake … OK",
        "Fingerprint sync … OK",
        "Quota window: {q}%",
        "Alloc batch: {b}",
        "Bypass heuristics … OK",
        "Proxy rotate … OK",
        "Session: {s}"
    ]
    for t in templ:
        ln = t.format(q=random.randint(70,97), b=batch, s=hex(random.getrandbits(40)))
        tag = random.choice(regions)
        typewrite(C+f"[{tag}] @{user} • {ln}"+RESET, 0.004)
        time.sleep(0.06)

def confetti(lines=4, width=56):
    syms = ['*','+','x','•','✦','✧','✪']
    cols = [R,G,Y,B,C,M,W]
    for _ in range(lines):
        print("".join(random.choice(cols)+random.choice(syms)+RESET for _ in range(width)))
        time.sleep(0.02)

def live_counter(target):
    total=0; barlen=44
    batch=random.choice([25,40,60,80,100,125])
    print(M+"\n[*] Streaming ghost-likes …"+RESET)
    while total<target:
        step = random.randint(int(batch*0.6), batch)
        total = min(target, total+step)
        filled = int(total/target*barlen)
        bar = G+"█"*filled+RESET+"░"*(barlen-filled)
        sys.stdout.write(C+f"Delivered: {W}{total:>5}/{target:<5}  {bar}\r"+RESET)
        sys.stdout.flush()
        time.sleep(random.uniform(0.05,0.11))
        if random.random()<0.08: sys.stdout.write("\n"+Y+"[!] Minor rate-limit smoothing …\n"+RESET); time.sleep(0.5)
        if random.random()<0.06: sys.stdout.write(B+"[i] Route shift applied …\n"+RESET)

def save_log(user, target):
    try:
        os.makedirs("logs", exist_ok=True)
        p = f"logs/tiktok_like_NEONv2_{int(time.time())}.log"
        with open(p,"w",encoding="utf-8") as f:
            f.write("HACKING WORLD — TikTok Like Booster (WORKING)\n")
            f.write(f"user=@{user}\nlikes={target}\n")
            f.write(f"time={time.ctime()}\n")
        return p
    except: return None

def main():
    neon_banner()
    matrix_rain(8, 60, 90)

    user = input(Y+"[+] Enter TikTok Username (without @): "+W).strip().lstrip('@') or "unknown_user"
    video = input(Y+"[+] Enter Video URL (optional): "+W).strip()
    print()

    spinner("[✓] Connecting to edge network", 3)
    spinner("[✓] Syncing device fingerprint", 2)
    wave_progress("[#] Establishing secure tunnel", 44, 55, 0.02)

    print(W+"\nSelect Like Package:"+RESET)
    pkgs=[("Lite",300),("Boost",1200),("Turbo",6500),("Ultra",12000)]
    for i,(n,v) in enumerate(pkgs,1):
        print(C+f"[{i}] {n:<6} → ~{v} likes"+RESET)
    try:
        idx = max(1, min(4, int(input(Y+"Choose (1-4): "+W))))
    except:
        idx = 2
    target = pkgs[idx-1][1]
    batch = random.choice([40,60,80,100,140])

    print()
    ghost_logs(user, target, batch)
    wave_progress("[#] Preparing like stream", 46, 50, 0.02)
    live_counter(target)
    print()
    wave_progress("[#] Verifying delivery receipts", 40, 40, 0.02)
    spinner("[✓] Clearing temporary artifacts", 2)

    clear(); neon_banner(); confetti(5, 66)
    print(G+"✅ PROCESS COMPLETED!"+RESET, W+f"Approximate likes queued for @{user}: "+G+str(target)+RESET)
    if video: print(C+"Target Video: "+W+video+RESET)
    print(Y+"Note:"+W+" This is a simulation/prank only — no real likes are sent.\n")

    log = save_log(user, target)
    if log: print(C+"[log saved] → "+W+log+RESET)
    input(W+"\nPress Enter to exit…"+RESET)

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt:
        print(RESET+"\n\nInterrupted by user.\n")