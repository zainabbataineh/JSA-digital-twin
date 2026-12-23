
import streamlit as st

st.set_page_config(
    page_title="JSA Digital Twin",
    page_icon="⚛️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F3F6FA;
}

h1, h2, h3 {
    color: #173653;
}
p, li, label, .stMarkdown {
    color: #172B3A !important;
}
.hero {
    background: linear-gradient(120deg, #102B46, #23617D);
    padding: 35px;
    border-radius: 18px;
    color: white;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #DCEAF3;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("⚛️ JSA Digital Twin")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Facility Overview",
        "Neutron Flux",
        "Simulation",
        "AI Application",
        "References"
    ]
)

# HOME PAGE
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>JSA Digital Twin</h1>
        <p>Neutron Flux Monitoring and Simulation Platform</p>
        <p>Jordan Subcritical Assembly</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown(
        "<h2 style='color:#173653;'>Welcome to JSA Digital Twin</h2>",
        unsafe_allow_html=True
    )

    st.image("jsa_vessel.jpg", width=550)

    st.markdown(
        "<p style='color:#173653; font-weight:bold;'>"
        "Jordan Subcritical Assembly (JSA)</p>",
        unsafe_allow_html=True
    )

    st.markdown("""
    <p style="color:#173653;">
    This platform presents a digital twin demonstration
    for neutron flux monitoring and simulation in the
    Jordan Subcritical Assembly (JSA).
    </p>
    """, unsafe_allow_html=True)

    st.info("DEMO MODE — Synthetic data is used for demonstration.")

    st.markdown(
        "<h3 style='color:#173653;'>Explore the Platform</h3>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🏢 Facility Overview")
        st.write("Explore the JSA facility and its main components.")

    with col2:
        st.markdown("### ⚛️ Neutron Flux")
        st.write("Explore neutron flux behavior and analysis.")

    with col3:
        st.markdown("### 📊 Simulation")
        st.write("Explore simulation scenarios and results.")


# FACILITY OVERVIEW PAGE
elif page == "Facility Overview":

    st.title("Facility Overview")

    st.subheader("Jordan Subcritical Assembly (JSA)")

    st.write("""
    The Jordan Subcritical Assembly (JSA) is a nuclear
    educational and research facility located at Jordan
    University of Science and Technology (JUST), in Irbid, Jordan.

    The facility became operational in 2013 and was established
    to support nuclear engineering education, student training,
    and experimental research.
    """)

    st.subheader("Main Characteristics")

    st.markdown("""
    - **Facility type:** Subcritical assembly.
    - **Fuel:** Low-enriched uranium dioxide (UO2).
    - **Fuel enrichment:** 3.4% U-235.
    - **Moderator and reflector:** Light water.
    - **Neutron source:** Plutonium-Beryllium (Pu-Be).
    """)

    st.subheader("Educational and Research Purpose")

    st.write("""
    JSA supports practical nuclear engineering education
    and experimental studies, including neutron flux
    measurements and reactor physics experiments.
    """)

    st.info(
        "The characteristics above describe the published "
        "facility design, not live operating measurements."
    )

    st.subheader("Facility Image")

    st.image("jsa_vessel.jpg", width=550)

    st.caption("Jordan Subcritical Assembly (JSA)")

    st.subheader("Scientific Sources")

    st.markdown("""
    - [Jordan Atomic Energy Commission — JSA](https://www.jaec.gov.jo/EN/ListDetails/The_Commissions_Facilities/1264/5)
    - [Xoubi (2013) — Design, Development and Installation of JSA](https://doi.org/10.1155/2013/197502)
    """)


# NEUTRON FLUX PAGE
elif page == "Neutron Flux":

    st.title("Neutron Flux Analysis")

    st.write("""
    This section will present neutron flux information
    and analysis related to the Jordan Subcritical Assembly.
    """)

    st.info(
        "DEMO MODE — Synthetic data only. "
        "No live reactor measurements are connected."
    )


# SIMULATION PAGE
elif page == "Simulation":

    st.title("Simulation Scenarios")

    st.write("""
    This section will allow users to explore demonstration
    scenarios and observe changes in simulated neutron flux.
    """)

    st.info(
        "Simulation features are under development. "
        "Demonstration results will not represent real reactor data."
    )


# REFERENCES PAGE
elif page == "References":

    st.title("Scientific References")

    st.markdown("""
    1. Xoubi, N. (2013).
       *Design, Development and Installation of Jordan Subcritical Assembly.*
       Science and Technology of Nuclear Installations.

       [Read the published paper](https://doi.org/10.1155/2013/197502)

    2. Jordan Atomic Energy Commission.
       *The Commission's Facilities — Jordan Subcritical Assembly.*

       [Official JSA information](https://www.jaec.gov.jo/EN/ListDetails/The_Commissions_Facilities/1264/5)

    3. Jordan University of Science and Technology.
       *Nuclear Reactor Laboratory — Introduction to JSA.*

       [Read the laboratory handout](https://www.just.edu.jo/FacultiesandDepartments/FacultyofEngineering/Departments/NuclearEngineering/Documents/NE%20448%20Handouts.pdf)
    """)
# AI APPLICATION PAGE
elif page == "AI Application":

    st.title("AI-Powered Digital Twin")
    st.caption("Neutron Flux Analysis & Prediction | Jordan Subcritical Assembly")

    st.info(
        "DEMO MODE: This application uses dummy inputs "
        "and simulated placeholder results only."
    )

    st.markdown("---")

    st.subheader("1. Scenario Inputs")

    col1, col2 = st.columns(2)

    with col1:
        fuel_rods = st.number_input(
            "Fuel rods loaded",
            min_value=1,
            max_value=313,
            value=100
        )

        source_distance = st.number_input(
            "Source distance (cm)",
            min_value=0.0,
            value=10.0
        )

    with col2:
        detector_distance = st.number_input(
            "Detector distance (cm)",
            min_value=0.0,
            value=20.0
        )

        alert_threshold = st.number_input(
            "Alert threshold (%)",
            min_value=0.0,
            value=10.0
        )

    st.markdown("---")

    st.subheader("2. Experimental Measurements")

    col3, col4 = st.columns(2)

    with col3:
        experimental_alpha = st.number_input(
            "Measured alpha (1/s)",
            min_value=0.0,
            value=0.0
        )

    with col4:
        alpha_uncertainty = st.number_input(
            "Measurement uncertainty (1/s)",
            min_value=0.0,
            value=0.0
        )

    st.markdown("---")

    if st.button(
        "Run AI Prediction",
        type="primary",
        use_container_width=True
    ):
        st.success("Demo prediction completed successfully!")

        st.subheader("3. AI Prediction Results")

        st.metric(
            "Predicted Alpha",
            "0.85 1/s"
        )

        st.warning(
            "Simulated placeholder result. "
            "This is not a real AI prediction or JSA measurement."
        )