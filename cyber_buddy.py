def get_response(message):
    msg = message.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! I'm your Cyber Buddy . Ask me about cyber security."

    elif "encryption" in msg:
        return ("Encryption is the process of converting readable data into an "
            "unreadable form (cipher text) using an algorithm and a key, so "
            "only authorized users can access the original information.")
    
    elif "decryption" in msg:
        return ("Decryption is the process of converting encrypted data "
            "(cipher text) back into its original readable form "
            "(plain text) using the correct key.")


    elif "password" in msg:
        return ("Use at least 12 characters with uppercase, lowercase, numbers, "
                "and special symbols to create a strong password.")

    elif "firewall" in msg:
        return ("A firewall is a security system that monitors and controls "
                "incoming and outgoing network traffic.")

    elif "digital signature" in msg:
        return ("A digital signature is a cryptographic technique used to verify "
            "the authenticity and integrity of a message or document. It is "
            "created using the sender's private key and verified using the "
            "public key.")


    elif "exit" in msg or "quit" in msg:
        return "Goodbye! Stay safe online."

    else:
        return "Sorry, I don't know about that yet. Try asking about encryption, decryption, password, firewall and digital signaturee."


def main():
    print(" Welcome to AI Cyber Buddy Chatbot!")
    print("Type 'exit' to quit.\n")

    while True:
        user = input("You: ")
        response = get_response(user)
        print("Buddy:", response)

        if "exit" in user.lower() or "quit" in user.lower():
            break


if __name__ == "__main__":
    main()
