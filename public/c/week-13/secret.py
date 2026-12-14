# Encryption: with the key the message is readable, without the key it is noise
# pip install cryptography   (already there in Colab)

from cryptography.fernet import Fernet

key = Fernet.generate_key()          # a random key: whoever has it can read the message
box = Fernet(key)

message = "Meet me at the library at 5"
locked = box.encrypt(message.encode())

print("key:      ", key.decode())
print("locked:   ", locked.decode()[:60], "...")
print("unlocked: ", box.decrypt(locked).decode())

# With a different key, opening fails
wrong = Fernet(Fernet.generate_key())
try:
    wrong.decrypt(locked)
except Exception:
    print("wrong key: cannot open")
