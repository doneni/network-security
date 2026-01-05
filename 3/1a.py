from Crypto.Hash import HMAC


key = input("[*] key: ")

h=HMAC.new(key.encode()) 


with open('./1.txt', 'rb') as infile:
	chunk = infile.read()
	h.update(chunk)
	mac = h.digest()
	print("[+] mac:", mac)
	infile.close()

with open('./H.txt', 'wb') as outfile:
	outfile.write(chunk) # write text file
	outfile.write(mac) # append HMAC below
	outfile.close()