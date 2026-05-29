import hashlib

def parolni_hash_qil(parol):
    return hashlib.sha256(parol.encode()).hexdigest()

parol = input("Parolni kiriting: ")
hash_parol = parolni_hash_qil(parol)
print("Hash parol:", hash_parol)
```

```python
import hmac
import hashlib

def parolni_hash_qil(parol, salt):
    return hmac.new(salt.encode(), parol.encode(), hashlib.sha256).hexdigest()

salt = "muhim_salt"
parol = input("Parolni kiriting: ")
hash_parol = parolni_hash_qil(parol, salt)
print("Hash parol:", hash_parol)
