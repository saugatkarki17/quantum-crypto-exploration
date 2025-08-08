# Shor's Algorithm — Classical Simulation

This project simulates the core ideas behind Shor’s Algorithm using classical Python code.  
It focuses on the mathematical structure of the algorithm without requiring a quantum computer.

The goal: factor a composite number `N` by exploiting the periodic behavior of modular exponentiation.  
It randomly selects a base `a`, computes the order `r` such that `a^r ≡ 1 mod N`,  
and then uses this information to derive non-trivial factors of `N`.

While it doesn’t provide quantum speedup, it captures the heart of Shor’s logic  
and is perfect for educational exploration of quantum algorithms using classical tools.
