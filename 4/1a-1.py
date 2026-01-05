from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# gen key pair
keyPair = RSA.generate(2048)
pubkey = keyPair.publickey()

# store key pair
priKeyPEM = keyPair.export_key(passphrase='1234')
pubKeyPEM = pubkey.export_key()

with open('./Alice_private.pem', 'wb') as f:
    f.write(priKeyPEM)

with open('./Alice_public.pem', 'wb') as f:
    f.write(pubKeyPEM)

