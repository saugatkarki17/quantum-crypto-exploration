# Quantum-Resistant System Meets AI – A Student Exploration

What happens when quantum computing threats challenge Cryptographic security, and today’s AI steps in to help?

This project, my senior summer research, dives into securing blockchain systems against quantum attacks using **Post-Quantum Cryptography (PQC)** and **Artificial Intelligence (AI)**. At its core, it simulates a hybrid security model combining the NIST-standardized **Kyber Key Encapsulation Mechanism (KEM)** with AI-driven anomaly detection to protect blockchain from both quantum and traditional threats.

Here’s what we explore:  
- Simulate secure blockchain transactions using quantum-resistant **Kyber KEM**.  
- Implement a simplified **Shor’s Algorithm** to understand quantum risks to classical cryptography (RSA and ECC).  
- Integrate **machine learning** (Isolation Forests and Autoencoders) to detect suspicious blockchain activity.  
- Approach cryptography as a blend of math, logic, and strategic defense.  

This student-led project is both a practical toolkit and a conceptual journey—merging quantum-resistant cryptography, AI, and blockchain into a hands-on experiment.  


## How to Run

Install all dependencies:

```bash
pip install -r requirements.txt
```


## What’s Inside

- **Kyber Simulation**: Tests the lattice-based Kyber KEM for secure key exchanges in blockchain.  
- **AI Anomaly Detection**: Uses Isolation Forests and Autoencoders to spot unusual transaction patterns.  
- **Shor’s Algorithm Demo**: Shows how quantum computing threatens RSA and ECC.  
- **Results**: Outputs in `results/`.  


## Limitations

- Relies on synthetic blockchain data, which may not fully mimic real-world scenarios.  
- Combining Kyber and AI may increase computational demands.  
- Integration with existing blockchain systems needs further testing.  

## Future Steps

- Test with real blockchain data.  
- Optimize Kyber and AI for faster performance.  
- Explore compatibility with popular blockchain platforms.  

Built with passion, Python, and a vision for a secure quantum future.