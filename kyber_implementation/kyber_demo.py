import os
from kyber_py.ml_kem import ML_KEM_768

def run_kyber_demo():
    os.makedirs("results", exist_ok=True)

    # Key Generation
    pk, sk = ML_KEM_768.keygen()

    # Encapsulation by B
    shared_key_b, ciphertext = ML_KEM_768.encaps(pk)

    # Decapsulation by A
    shared_key_a = ML_KEM_768.decaps(sk, ciphertext)

    # Verify
    assert shared_key_b == shared_key_a
    print("Kyber Key Exchange Successful!")
    print(f"Shared Key (A): {shared_key_a.hex()}")

    # Save output
    with open("results/shared_keys_output.txt", "w") as f:
        f.write("Kyber Key Exchange Successful!\n")
        f.write(f"Shared Key (A): {shared_key_a.hex()}\n")
        f.write(f"Shared Key (B):   {shared_key_b.hex()}\n")
    print("Shared keys saved to results/shared_keys_output.txt")

if __name__ == "__main__":
    run_kyber_demo()
