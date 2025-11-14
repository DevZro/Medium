# 📚 Medium Code Repository  
A centralized home for all the code used across my Medium articles and series.  
Each series has its own folder, with clean project structures and isolated dependencies.

---

## 📂 Repository Structure

```text
.
├── The Art of Secrecy/
│   ├── ...cipher implementations
│   ├── requirements.txt
│
├── Neural Networks Demystified/
│   ├── ...numpy-based neural network implementations
│   ├── requirements.txt
│
└── README.md
```

---

## 🧠 Neural Networks Demystified

**Neural Networks Demystified** is a step-by-step journey into how neural networks *really* work under the hood—implemented entirely from scratch using **only NumPy**.  
The goal is to remove the “magic” behind deep learning and rebuild everything with pure math and simple code.

This folder contains all code used throughout the Medium series.

---

### 📂 What’s Inside

- **Foundations of Neural Networks**
  - Neurons and perceptrons  
  - Vectorized forward passes  
  - Activation functions 
  - Loss functions

- **Backpropagation from Scratch**
  - Deriving gradients step-by-step  
  - Implementing full backprop in NumPy  
  - Working with batches & vectorization  
  - Gradient descent and optimization basics  

- **Building a Fully Functional Network**
  - Dense layers  
  - Parameter initialization  
  - Training loops  
  - Accuracy tracking 

- **Hands-On Projects**
  - Simple classification problems 
  - MNIST classifier (NumPy-only implementation)  

---

### 📦 Dependencies

This entire series is intentionally lightweight.

Typical dependencies include:

Neural Networks Demystified/requirements.txt

To install:

```cmd
cd "Neural Networks Demystified"
pip install -r requirements.txt
```
---

## 🔐 The Art of Secrecy

**The Art of Secrecy** is a hands-on exploration of classical and modern cryptographic systems.  
Every article in the series is paired with clean Python implementations that reveal how these ciphers really work under the hood.

This folder contains all code related to the series: individual cipher implementations, utilities, demos, and full cryptographic machines.

### 📂 What’s Inside

- **Classical Cipher Implementations**
  - Caesar Cipher  
  - Vigenère Cipher  
  - Substitution Cipher

- **🧩 Enigma Machine Implementation**
  A full, modular simulation of the German WWII Enigma machine, including:
  - Rotors (with ring settings & turnover positions)  
  - Reflectors  
  - Plugboard  
  - Complete encryption/decryption pipeline  
  - Support for custom rotor orders and configurations  

---

### 📦 Dependencies

Most cipher implementations require **only base Python**.  
If any optional scripts require external libraries, they are included in:

The Art of Secrecy/requirements.txt

To install:

```cmd
cd "The Art of Secrecy"
pip install -r requirements.txt
```
---
📬 Contact

For full articles and explanations, visit my Medium profile:
<https://medium.com/@monsieurblue00>