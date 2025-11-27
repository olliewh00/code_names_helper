# 🕵️‍♂️ Codenames Spymaster AI

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg?style=for-the-badge&logo=flask&logoColor=white)
![Gensim](https://img.shields.io/badge/Gensim-NLP-orange.svg?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success.svg?style=for-the-badge)

> **"The ultimate co-pilot for your next game night."**

---

## 📖 The Origin Story

We've all been there. The room is silent. The timer is flipping. You're sitting in the **Spymaster's chair**, staring at a grid of 25 words. Your team is counting on you.

You see **"King"**, **"Queen"**, and **"Crown"** on the board. *Easy, right?* 
But then you notice the **Assassin** word is **"Prince"**. 💀

Suddenly, your mind goes blank. The pressure mounts. You can't risk it. You end up giving a weak clue for just one word, and the turn passes. **Defeat.**

For me, the hardest part of playing *Codenames* has always been the mental gymnastics required to connect disparate words while tiptoeing around the dangerous ones. I wanted a tool that could think laterally, find those hidden connections, and mathematically ensure I wasn't leading my team into a trap.

That's why I built **Codenames Spymaster AI**. It uses advanced Natural Language Processing to calculate the perfect clues, acting as a digital super-brain for your team.

---

## ✨ Features

*   🧠 **Neural Network Brain**: Powered by **50-dimensional GloVe word vectors** to understand deep semantic relationships between words.
*   🛡️ **Smart Risk Assessment**: Automatically calculates a "Risk Score" against **Enemy** and **Assassin** words. It knows when a clue is too dangerous!
*   🎨 **Premium UI**: A sleek, dark-mode interface designed with **Glassmorphism** and smooth animations.
*   ⚡ **Instant Analysis**: Generates 20+ potential clues in milliseconds.

---

## 🚀 Getting Started

### Prerequisites

*   Python 3.11+
*   `pip`

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/codenames_helper.git
    cd codenames_helper
    ```

2.  **Set up the Virtual Environment**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install Dependencies**
    ```bash
    pip install flask gensim
    ```

4.  **Download the Model**
    *Place your GloVe model file (`wiki_giga_2024_50_MFT20_vectors_seed_123_alpha_0.75_eta_0.075_combined.txt`) in the project root.*

### 🎮 Usage

1.  **Launch the App**
    ```bash
    ./venv/bin/python3 app.py
    ```

2.  **Access the Interface**
    Open your browser and go to `http://127.0.0.1:5000`

3.  **Dominate the Game**
    *   Enter your **Target Words** (e.g., `apple, banana, pie`).
    *   Add **Enemy Words** to avoid.
    *   Mark the **Assassin Word**.
    *   Hit **Generate** and watch the magic happen! ✨

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | ![Python](https://img.shields.io/badge/-Python-black?logo=python) | Core logic and scripting |
| **Web Framework** | ![Flask](https://img.shields.io/badge/-Flask-black?logo=flask) | Lightweight web server |
| **NLP Engine** | **Gensim** | Vector space modeling and similarity search |
| **Model** | **GloVe** | Global Vectors for Word Representation |
| **Frontend** | **HTML5 / CSS3** | Custom dark theme with animations |

---

<div align="center">

**Built with ❤️ for Board Game Geeks everywhere.**

</div>
