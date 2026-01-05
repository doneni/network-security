import base64
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_PSS
from Crypto.Hash import SHA

key = RSA.generate(2048)
pubKey = key.publickey()
pubkeyDER = pubKey.export_key(format='DER')

with open('./public.der', 'wb') as f:
    f.write(pubkeyDER)

with open('./1.txt', 'r') as f:
    data = f.read()

    hash = SHA.new()
    hash.update(data.encode())

    signer = PKCS1_PSS.new(key)
    sig = signer.sign(hash)

    with open('./sig.txt', 'w') as g:
        g.write(base64.b64encode(sig).decode())
