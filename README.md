# 🚂 Train Station Placement Optimization – AI Project

## 📘 Project Summary

This project was developed as part of the course **Introduction to Artificial Intelligence**, and aims to solve a real-world inspired problem:  
> **Where should train stations be placed in order to efficiently serve families spread across a territory?**

To solve this, two AI algorithms were implemented and compared:
- **Genetic Algorithm**
- **A\* (A-Star) Search**

The optimization is based on minimizing both:
- The **number of train stations**
- The **average travel cost** for families to reach the nearest station

---

## 🧠 Algorithms Implemented

### ✅ Genetic Algorithm
- Evolves a population of candidate solutions.
- Uses crossover, mutation, and fitness evaluation.
- Auto-adjusts the number of stations to meet constraints.
- Repeats over several generations (up to 100 per run).

### ✅ A* Search
- An informed search strategy.
- Prioritizes solutions with lower estimated total cost.
- Uses heuristics based on current placement cost.

---

## 📊 Optimization Objective

Each solution is evaluated with the cost function:
Total Cost = 1000 × (Number of Stations) + 100 × (Average Cost Per Family)


Constraints:
- Average cost per family (B) must be **< 3**
- Distance is based on **Chebyshev metric** (max(Δx, Δy))
- Movement cost per distance:

| Distance | Cost |
|----------|------|
| 0 or 1   | 0    |
| 2        | 1    |
| 3        | 2    |
| 4        | 4    |
| 5        | 8    |
| ≥6       | 10   |

---

## 🗂 Project Structure

| File               | Description                                 |
|--------------------|---------------------------------------------|
| `main.py`          | Menu interface and result visualization     |
| `a_star.py`        | A\* algorithm implementation                |
| `alg_genetico.py`  | Genetic algorithm implementation            |
| `mapa.py`          | Contains predefined map instances (grids)   |
| `e-fólio B.pdf`    | Project specification (in Portuguese)       |

---

## 🧪 How to Run

### ✅ Requirements
- Python 3.8 or later

### ▶️ Run the application
```bash
python main.py

