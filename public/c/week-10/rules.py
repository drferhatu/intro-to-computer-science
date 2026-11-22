# A spam filter the old way: a person writes the rules

def is_spam(message):
    text = message.lower()
    if "free" in text:
        return True
    if "prize" in text:
        return True
    return False


for message in ["Win a FREE prize now", "Lab 8 is due on Friday", "Are you free for lunch?", "Cheap watches, click here"]:
    print(f"{message!r:30} → {'spam' if is_spam(message) else 'ok'}")
