import os
import subprocess
from asyncio import print_call_graph

path = ".\\"
#name = ["Google", "Cloudflare", "Quad9","AdGuard"]
name = []
DNS = ["8.8.8.8", "1.1.1.1", "9.9.9.9", "94.140.14.14"]
count = int(input("How many pings?: "))

#count = 5

def about_checker():
    if os.path.isfile(path+"about.txt"):
        print("The file exists")
    else:
        print("The file does not exist")
        with open("about.txt", "w") as f:
            f.write("""
    This program will find the best dns server, from Google, Cloudflare, Quad9 and AdGuard.
    
    1)need to make sure you have psping.exe installed in the same file directory
    2) enter how many pings you would like
    3) can add ip addresses in the DNS list. (fix name index)
            """)
def hostname():
    for i in range(0, len(DNS)):
        #hostname_command = f"FOR /F \"tokens=2 delims= \" %A in ('2^>NUL NSLOOKUP \"{DNS[i]}\" ^| FINDSTR /C:\"Name:\"') do @ECHO %A"
        name.append(subprocess.check_output(f"FOR /F \"tokens=2 delims= \" %A in ('2^>NUL NSLOOKUP \"{DNS[i]}\" ^| FINDSTR /C:\"Name:\"') do @ECHO %A", shell=True).decode().strip())

def creates_file():
    command = f"-n {count} -i 0.1"
    #print(f"{path}\\psping.exe {command} {DNS[0]}")
    saved_pings = ""
    for i in range(len(DNS)):
        saved_pings += f"\n\n--- {name[i]} ---\n\n"
        saved_pings += str(subprocess.check_output(f"{path}\\psping.exe {command} {DNS[i]}", shell=True).decode().strip())
    with open("PingInformation.txt", "w") as f:
        f.write(saved_pings)



def file_extractor():
    with open("PingInformation.txt", "r") as file:
        content = file.read()
        #print(content)
    avg = [i for i in range(len(content)) if content.startswith("Average", i)]
    ms = [i for i in range(len(content)) if content.startswith("ms", i)]
    #print(avg)
    #print(ms)
    ping_avg = []

    for x in range(0, len(avg)):
        for i in range(0,len(ms)):
            if avg[x] < ms[i]:
                print(f"--- {name[x]} ---")
                print(content[avg[x]:ms[i] + 2] + "\n")
                #print(float(content[avg[x]+10:ms[i]]))
                ping_avg.append(float(content[avg[x]+10:ms[i]]))
                break

    #print(ping_avg)
    first = ping_avg[0]
    for i in range(0, len(ping_avg)):
        if first > ping_avg[i]:
            first = ping_avg[i]
    #print(first)
    #print(first)
    place = 0;
    for i in range(0, len(ping_avg)):
        if first == ping_avg[i]:
            place = i
            break
    print(f"Best server is {name[place]}, with {ping_avg[place]}ms")
def main():
    try:
        print("[LOADING]")
        hostname()
        #about_checker()
        creates_file()

        file_extractor()
    except:
        print("Please try again later.")

if __name__ == "__main__":
    main()