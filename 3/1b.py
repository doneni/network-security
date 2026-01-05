from Crypto.Hash import HMAC


key = input("[*] key: ")

h=HMAC.new(key.encode())


with open('./H.txt', 'rb') as infile:
    chunk = infile.read()
    mac1 = chunk[-16:]
    chunk = chunk[:-16]

    h.update(chunk)
    mac2 = h.digest()
    print("[+] origin mac:", mac1)
    print("[+] calculated mac:", mac2)

    if (mac1 == mac2):
        print("[+] integrity test passed")
    else:
        print("[-] integrity got ruined...")
    
    infile.close()