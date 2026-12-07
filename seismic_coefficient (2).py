# Evaluating a building's seismic coefficient (C = A * B * I / R)
# Streamlit app based on Iran's seismic design code (Standard No. 2800)

import streamlit as st
import pandas as pd


# Title and short explanation

st.markdown(
    '<p style="font-family:sans-serif; font-size:25px; font-weight:900">'
    "The Evaluation of Building's Seismic Coefficient</p>",
    unsafe_allow_html=True,
)
st.markdown(
    '<p style="font-family:sans-serif; font-size:15px; font-weight:300">'
    "Seismic coefficients are dimensionless values that represent the maximum "
    "earthquake acceleration as a fraction of the acceleration due to gravity. "
    "Typical values are in the range of 0.1 to 0.3.</p>",
    unsafe_allow_html=True,
)


# Design base acceleration (A) by city

CITY_A = {
    'Tehran': 0.35, 'Tabriz': 0.35, 'Ghazvin': 0.35, 'Karaj': 0.35,
    'Kerman': 0.35, 'Eslamshahr': 0.35, 'Bumehen': 0.35, 'Pardis': 0.35,
    'Damavand': 0.35, 'Dizin': 0.35, 'Rudehen': 0.35, 'Rey': 0.35,
    'Suleghan': 0.35, 'Sufian': 0.35,
    'Shiraz': 0.3, 'Rasht': 0.3, 'Ardebil': 0.3, 'Bushehr': 0.3,
    'Hamedan': 0.3, 'Qeshm': 0.3, 'Kish': 0.3, 'Qom': 0.3, 'Semnan': 0.3,
    'Zanjan': 0.3, 'Kermanshah': 0.3, 'Orumieh': 0.3, 'Zahedan': 0.3,
    'Bandar Abbas': 0.3, 'Khoram Abad': 0.3, 'Sanandaj': 0.3, 'Gorgan': 0.3,
    'Sari': 0.3, 'Shahr Kord': 0.3, 'Bojnourd': 0.3, 'Birjand': 0.3,
    'Yasuj': 0.3, 'Robat Karim': 0.3, 'Parand': 0.3,
    'Esfehan': 0.25, 'Yazd': 0.25, 'Ahvaz': 0.25, 'Arak': 0.25, 'Eilam': 0.25,
    'Abadan': 0.2,
}


# Sidebar inputs

st.sidebar.header("Help us to know more about your building's information:")

city = st.sidebar.selectbox('City:', tuple(CITY_A.keys()))
soil = st.sidebar.radio('Type of soil:', (1, 2, 3, 4))
height = st.sidebar.number_input('Height of building (m):', min_value=0.1, value=20.0)
lbs = st.sidebar.selectbox('Lateral bearing system:', ('Steel', 'Concrete', 'Other'))
I = st.sidebar.radio('Importance coefficient of building:', (1.4, 1.2, 1.0, 0.8))
R = st.sidebar.slider('Behaviour coefficient of building:', 3.0, 7.5, 4.0, 0.5)
iframe = st.sidebar.radio('Does your building have any infilled frames?', ('Yes', 'No'))

st.markdown(
    '<p style="font-family:sans-serif; font-size:18px">Your building information:</p>',
    unsafe_allow_html=True,
)
st.write(pd.DataFrame(
    {'City': city, 'Soil': soil, 'Height (m)': height, 'Lateral system': lbs,
     'Importance (I)': I, 'Behaviour (R)': R, 'Infilled frame': iframe},
    index=[0],
))


# A: design base acceleration

A = CITY_A[city]
high_risk = A >= 0.3   # very high and high seismic hazard zones


# T0, Ts, S, S0 from soil type

if soil == 1:
    t0, ts, s, s0 = 0.1, 0.4, 1.5, 1.0
elif soil == 2:
    t0, ts, s, s0 = 0.1, 0.5, 1.5, 1.0
elif soil == 3:
    t0, ts, s, s0 = 0.15, 0.7, 1.75, 1.1
else:  # soil type 4
    t0, ts = 0.15, 1.0
    s, s0 = (1.75, 1.1) if high_risk else (2.25, 1.3)


# T: fundamental period of the building

if lbs == 'Steel':
    t = 0.08 * height ** 0.75
elif lbs == 'Concrete':
    t = 0.05 * height ** 0.9
else:  # other systems
    t = 0.05 * height ** 0.75

# Infilled frames reduce the period of steel and concrete frames
if iframe == 'Yes' and lbs in ('Steel', 'Concrete'):
    t *= 0.8


# B1: design spectrum

if t < t0:
    b1 = s0 + (s - s0 + 1) * (t / t0)
elif t <= ts:
    b1 = s + 1
else:
    b1 = (s + 1) * (ts / t)


# N: spectrum modification factor

n_max = 0.7 if high_risk else 0.4
if t <= ts:
    N = 1.0
elif t < 4:
    N = (n_max / (4 - ts)) * (t - ts) + 1
else:
    N = 1 + n_max


# Final evaluation

B = b1 * N
C = (A * B * I) / R

st.markdown(
    '<p style="font-family:sans-serif; font-size:25px; color:Purple; font-weight:700">'
    'Your building seismic coefficient is:</p>',
    unsafe_allow_html=True,
)
st.write(round(C, 4))
