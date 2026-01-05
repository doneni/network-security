import base64
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_PSS
from Crypto.Hash import SHA

public = None
sig = None
data = None

with open('./public.der', 'rb') as f:
    public = f.read()

with open('./sig.txt', 'r') as f:
    sig = f.read()

with open('./1.txt', 'r') as f:
    data = f.read()

pubKey = RSA.importKey(public)
sig = base64.b64decode(sig.encode())

hash = SHA.new()
hash.update(data.encode())

verifier = PKCS1_PSS.new(pubKey)

res = verifier.verify(hash, sig)

if res:
    print('verified')
else:
    print('not verified')
