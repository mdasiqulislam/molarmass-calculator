
import streamlit as st
import pandas as pd
import plotly.express as px
from molmass import Formula
import re

ELEMENTS = set("""
H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca
Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr
Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd
Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg
Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm
Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og
""".split())


def validate_formula(compound):
    tokens = re.findall(r"[A-Z][a-z]?|\d+|[()]", compound)

    if "".join(tokens) != compound:
        return False

    for token in tokens:
        if token.isalpha() and token not in ELEMENTS:
            return False

    balance = 0
    for token in tokens:
        if token == "(":
            balance += 1
        elif token == ")":
            balance -= 1
        if balance < 0:
            return False

    return balance == 0


st.set_page_config(
    page_title="Molar Mass Calculator",
    page_icon="⚗️",
    layout="wide"
)

st.title("⚗️ Molar Mass Calculator")
st.caption("A scientific tool for calculating molecular mass and elemental composition.")

st.divider()

col1, col2 = st.columns([3, 1])

with col1:
    compound = st.text_input(
        "Enter Chemical Formula",
        placeholder="Example: H2SO4"
    )

with col2:
    st.write("")
    st.write("")
    calculate = st.button("Calculate", type="primary", use_container_width=True)

if calculate:
    if not compound:
        st.warning("Please enter a chemical formula.")

    elif not validate_formula(compound):
        st.error("Invalid chemical formula.")

    else:
        try:
            formula = Formula(compound)
            composition = formula.composition()

            st.success("Calculation completed successfully!")

            st.subheader("Calculation Results")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Molar Mass", f"{formula.mass:.3f} g/mol")

            with col2:
                st.metric("Number of Elements", len(composition))

            data = []

            for element, item in composition.items():
                contribution = item.mass
                percentage = contribution / formula.mass * 100

                data.append({
                    "Element": element,
                    "Atom Count": item.count,
                    "Mass (g/mol)": round(contribution, 3),
                    "Percentage (%)": round(percentage, 2)
                })

            df = pd.DataFrame(data)

            st.subheader("Elemental Composition")
            st.dataframe(df, use_container_width=True, hide_index=True)

            st.subheader("Percentage Composition")

            fig = px.pie(
                df,
                names="Element",
                values="Percentage (%)",
                hole=0.4
            )

            st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Calculation error: {e}")

st.divider()

st.subheader("Try Example Compounds")

examples = ["H2O", "CO2", "NaCl", "H2SO4", "Ca(OH)2", "CH4"]

st.write(" | ".join(examples))

st.caption("Developed using Python, Streamlit, Pandas and Molmass.")
