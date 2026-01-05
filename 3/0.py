from Crypto.Hash import SHA384
from bitstring import BitArray


for i in range (10000000) :
	b= i.to_bytes(5, 'big')
	h=SHA384.new(b) 
	hash=h.digest()

	difficulty = 3
#	c=BitArray( hash)
#	print (hash[0:difficulty], c.bin[:8 * difficulty])
	
	if hash[0:difficulty] == bytes(difficulty) :	
		c=BitArray(hash)
		print ("[+] found", i, c.bin[:(8 * difficulty)]) 
		break