# Kyber ML-KEM-768 Post-Quantum Key Exchange – Explanation

This document explains the logic and learning behind a basic **post-quantum key exchange implementation** using the Kyber ML-KEM-768 scheme, written in Python as part of an educational project.

---

## Project Purpose

This project aims to explore the **fundamentals of post-quantum cryptography** by implementing a secure key exchange mechanism using Kyber, one of the NIST-selected algorithms for quantum-safe encryption.

Through this project, I am learning to:

- Understand **how public key cryptography works** in a post-quantum setting
- Implement and verify a **Key Encapsulation Mechanism (KEM)**
- Use and document modern cryptographic libraries (e.g., `kyber_py`)
- Practice saving and validating shared secrets between two parties

---

## What the Code Does

This part simulates a **two-party key exchange**:

1. **Key Generation**
   - One party generates a public and private key pair using `ML_KEM_768.keygen()`

2. **Encapsulation**
   - The second party (B) uses the public key to generate a ciphertext and a shared secret key using `ML_KEM_768.encaps(pk)`

3. **Decapsulation**
   - The first party (A) uses the ciphertext and her private key to recover the shared secret using `ML_KEM_768.decaps(sk, ciphertext)`

4. **Verification**
   - The code checks that both parties computed the same shared key

5. **Result Storage**
   - The shared keys are saved to a local text file for verification

