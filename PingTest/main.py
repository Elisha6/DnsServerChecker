import os
import subprocess

path = "C:\\Users\\jtemo\\Downloads\\PingTest\\"
name = ["Google", "Cloudflare", "Quad9","AdGuard"]
DNS = ["8.8.8.8", "1.1.1.1", "9.9.9.9", "94.140.14.14"]
count = 5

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

def creates_file():
    command = f"-n {count} -i 0.1"
    print(f"{path}\\psping.exe {command} {DNS[0]}")
    saved_pings = ""
    for i in range(len(DNS)):
        saved_pings += f"\n\n--- {name[i]} ---\n\n"
        saved_pings += str(subprocess.check_output(f"{path}\\psping.exe {command} {DNS[i]}", shell=True).decode().strip())
    with open("PingInformation.txt", "w") as f:
        f.write(saved_pings)

def file_extractor():
    with open("example.txt", "r") as file:
        content = file.read()
        print(content)

def main():
    about_checker()
    creates_file()
    #file_extractor()
if __name__ == "__main__":
    main()