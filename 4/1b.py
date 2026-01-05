from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

with open('./Alice_public.pem', 'rb') as f:
    chunk = f.read()
    pubKey = RSA.importKey(chunk)

    encryptor = PKCS1_OAEP.new(pubKey)

    with open('./1.txt', 'r') as g:
        data = g.read()
        encrypted = encryptor.encrypt(data.encode())

        with open('./Enc.txt', 'wb') as h:
            h.write(encrypted)
    
