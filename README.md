# Seismic Coefficient Calculator

**Live app:** https://seismic-coefficient-calculator.streamlit.app/

A small web app that calculates a building's seismic coefficient (C) from a few basic inputs, following the method in Iran's seismic design code (Standard No. 2800).

Built with Python and Streamlit as a course project (2021), together with Mehdi Akbari.

<img width="1920" height="999" alt="1796669175189_image" src="https://github.com/user-attachments/assets/54089f6c-228d-41de-bf69-73c1ccb2b6f6" />

## What it does

You choose the building's details in the sidebar:

- City (sets the design base acceleration, A)
- Soil type (1 to 4)
- Building height (m)
- Lateral load-bearing system (steel, concrete or other)
- Importance coefficient (I)
- Behaviour coefficient (R)
- Whether the building has infilled frames

The app then works out:

1. The building's fundamental period, T
2. The design spectrum value, B1, from the soil parameters
3. The modification factor, N
4. The building response factor, B = B1 × N
5. The seismic coefficient, **C = A × B × I / R**

## How to run it

```bash
pip install -r requirements.txt
streamlit run seismic_coefficient.py
```

The app opens in your browser at `http://localhost:8501`.

## Note

This is a learning project. It is not a substitute for a structural engineer's design calculations.
