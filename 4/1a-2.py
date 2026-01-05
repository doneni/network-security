from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

in_pass = input('[+] passphase: ')

with open('./Alice_private.pem', 'rb') as f:
    prikeyPEM = f.read()

    keyPair = RSA.importKey(prikeyPEM, passphrase=in_pass)

    decryptor = PKCS1_OAEP.new(keyPair)

    with open('./Enc.txt', 'rb') as g:
        encrypted = g.read()
        
        decrypted = decryptor.decrypt(encrypted)
        print(decrypted.decode())
