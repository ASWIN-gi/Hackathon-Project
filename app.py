import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="Q-Random",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Sidebar Navigation
st.sidebar.title("⚛️ Q-Random")
st.sidebar.caption("Quantum Randomness Simulator")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Classical Generator",
        "Quantum Simulator",
        "Comparison",
        "Experiments",
        "Download"
    ]
)

if page == "Home":

    st.title("⚛️ Q-Random")
    st.subheader("Interactive Quantum Random Number Generator")
    st.markdown("""
    ### Welcome to Q-Random! ⚛️

    Explore the fascinating world of quantum computing
    through interactive simulations.

    Generate random bits, understand quantum measurement,
    and compare classical and simulated quantum results.
    """)
    st.divider()

    st.subheader("Explore Q-Random")
    st.caption("Choose a section from the sidebar to begin exploring.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🎲 Classical Generator")
        st.write("Generate pseudo-random binary sequences.")

    with col2:
        st.markdown("### ⚛️ Quantum Simulator")
        st.write("Explore superposition, Hadamard gates and measurement.")

    with col3:
        st.markdown("### 📊 Randomness Analysis")
        st.write("Compare distributions and calculate entropy.")

    st.divider()
    st.subheader("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Generators", "2", help="Classical and simulated quantum")
    col2.metric("Quantum Gates", "1", help="Hadamard gate")
    col3.metric("Maximum Binary Entropy", "1 bit", help="For a balanced binary distribution")
    st.divider()

    st.subheader("How Does Q-Random Work?")

    st.write("""
    Q-Random demonstrates two approaches to generating binary outcomes:

    **1. Classical Approach:** Uses NumPy to generate pseudo-random
    binary values (0 and 1).

    **2. Quantum Simulation:** Starts with a qubit in the |0⟩ state,
    applies the Hadamard gate to create an equal superposition,
    and simulates measurement outcomes.

    The results are compared using frequency distributions
    and Shannon entropy.
    """)

    st.warning(
        "This project simulates ideal quantum measurement using "
        "classical software. It does not use actual quantum hardware."
    )

    
# Classical Generator
if page == "Classical Generator":
    
    st.title("Classical Random Number Generator")
    st.write("""
    Generate binary sequences using NumPy's pseudo-random
    number generator. Each bit can be either 0 or 1.
    """)

    n = st.slider("Select number of bits", 100, 10000, 1000, 100)

    if st.button("Generate Classical Bits"):
        classical_bits = np.random.randint(0, 2, n)

        zeros = np.sum(classical_bits == 0)
        ones = np.sum(classical_bits == 1)

        st.write("Zeros:", int(zeros))
        st.write("Ones:", int(ones))

        st.bar_chart({"Frequency": [zeros, ones]})
# Classical Generator
if page == "Quantum Simulator":
    st.header("2. Quantum Measurement Simulation")
    st.write("""
    Explore how a qubit enters superposition using the Hadamard gate.
    Then simulate quantum measurement to generate binary outcomes.
    """)

    st.write("We begin with a qubit in state |0⟩ and apply the Hadamard gate.")

    H = (1 / np.sqrt(2)) * np.array([
        [1, 1],
        [1, -1]
    ])

    initial_state = np.array([1, 0])
    final_state = H @ initial_state

    probabilities = np.abs(final_state) ** 2

    st.write("Initial state:", initial_state)
    st.write("After Hadamard gate:", final_state)

    st.write("Probability of measuring 0:", round(probabilities[0], 2))
    st.write("Probability of measuring 1:", round(probabilities[1], 2))

    quantum_n = st.slider(
        "Number of quantum measurements",
        100, 10000, 1000, 100,
        key="quantum_slider"
    )

    if st.button("Run Quantum Measurement"):
        measurements = np.random.choice(
            [0, 1],
            size=quantum_n,
            p=probabilities
        )

        zeros = np.sum(measurements == 0)
        ones = np.sum(measurements == 1)

        st.write("Measured 0:", int(zeros))
        st.write("Measured 1:", int(ones))

        st.bar_chart({"Frequency": [zeros, ones]})

# Classical vs Quantum Comparison
if page == "Comparison":
        
        st.header("3. Classical vs Quantum Comparison")
        st.write("""
    Compare the output of classical pseudo-random generation
    and simulated quantum measurement using binary frequencies.
    """)

        comparison_n = st.slider(
            "Select sample size for comparison",
            100, 10000, 1000, 100,
            key="comparison_slider"
        )

        if st.button("Compare Generators"):

            classical = np.random.randint(0, 2, comparison_n)

            quantum = np.random.choice(
                [0, 1],
                size=comparison_n,
                p=[0.5, 0.5]
            )

            classical_ones = np.sum(classical == 1)
            quantum_ones = np.sum(quantum == 1)

            st.write("Classical 1s:", int(classical_ones))
            st.write("Quantum simulation 1s:", int(quantum_ones))

            import pandas as pd

            comparison_df = pd.DataFrame({
                "Bit": ["0", "1"],
                "Classical": [
                    np.sum(classical == 0),
                    classical_ones
                ],
                "Quantum Simulation": [
                    np.sum(quantum == 0),
                    quantum_ones
                ]
            })

            st.bar_chart(comparison_df.set_index("Bit"))

    
# Experiments Page
if page == "Experiments":

    # Entropy Comparison
    st.header("4. Entropy Comparison")
    st.write("""
    Explore randomness through entropy calculations, custom
    probability settings and distribution visualizations.
    """)

    if st.button("Calculate Entropy"):

        classical = np.random.randint(0, 2, 1000)
        quantum = np.random.choice([0, 1], size=1000, p=[0.5, 0.5])

        def calculate_entropy(bits):
            p0 = np.sum(bits == 0) / len(bits)
            p1 = np.sum(bits == 1) / len(bits)

            entropy = 0
            for p in [p0, p1]:
                if p > 0:
                    entropy -= p * np.log2(p)

            return entropy

        classical_entropy = calculate_entropy(classical)
        quantum_entropy = calculate_entropy(quantum)

        st.write("Classical Entropy:", round(classical_entropy, 4), "bits")
        st.write("Quantum Simulation Entropy:", round(quantum_entropy, 4), "bits")

        entropy_df = pd.DataFrame({
            "Generator": ["Classical", "Quantum Simulation"],
            "Entropy": [classical_entropy, quantum_entropy]
        })

        st.bar_chart(entropy_df.set_index("Generator"))

        st.caption("Maximum possible binary Shannon entropy is 1 bit. Similar entropy values do not prove true randomness.")

    # Custom Probability Experiment
    st.header("5. Custom Probability Experiment")

    p0 = st.slider(
        "Select probability of measuring 0",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.1
    )

    p1 = 1 - p0

    st.write("Probability of 0:", round(p0, 2))
    st.write("Probability of 1:", round(p1, 2))

    if st.button("Run Custom Experiment"):

        measurements = np.random.choice(
            [0, 1], size=1000, p=[p0, p1]
        )

        zeros = np.sum(measurements == 0)
        ones = np.sum(measurements == 1)

        st.write("Measured 0:", int(zeros))
        st.write("Measured 1:", int(ones))

        probability_df = pd.DataFrame({
            "Bit": ["0", "1"],
            "Frequency": [int(zeros), int(ones)]
        })

        st.bar_chart(probability_df.set_index("Bit"))

    # Randomness Distribution Histogram
    st.header("7. Randomness Distribution Histogram")

    if st.button("Generate Distribution Histogram"):

        classical = np.random.randint(0, 2, 1000)
        quantum = np.random.choice([0, 1], size=1000, p=[0.5, 0.5])

        fig, ax = plt.subplots(figsize=(8, 4))

        ax.hist(classical, bins=[-0.5, 0.5, 1.5],
                alpha=0.6, label="Classical")

        ax.hist(quantum, bins=[-0.5, 0.5, 1.5],
                alpha=0.6, label="Quantum Simulation")

        ax.set_xticks([0, 1])
        ax.set_xlabel("Bit Value")
        ax.set_ylabel("Frequency")
        ax.set_title("Randomness Distribution Comparison")
        ax.legend()

        st.pyplot(fig)


# Quantum Circuit Page
if page == "Quantum Simulator":

    st.header("6. Quantum Circuit Visualization")

    st.write("A simple representation of the quantum measurement process:")

    fig, ax = plt.subplots(figsize=(9, 2))
    ax.plot([0, 8], [0, 0], color="black", linewidth=2)

    ax.text(0.5, 0.25, "|0⟩", fontsize=16, ha="center")

    ax.add_patch(plt.Rectangle((2, -0.35), 1, 0.7, fill=False, linewidth=2))
    ax.text(2.5, 0, "H", fontsize=16, ha="center", va="center")

    ax.add_patch(plt.Rectangle((5, -0.35), 1, 0.7, fill=False, linewidth=2))
    ax.text(5.5, 0, "M", fontsize=16, ha="center", va="center")

    ax.text(7, 0.25, "0 or 1", fontsize=14, ha="center")

    ax.set_xlim(0, 8)
    ax.set_ylim(-0.8, 0.8)
    ax.axis("off")

    st.pyplot(fig)


# Download Page
if page == "Download":

    st.header("8. Download Random Bits")
    st.write("""
    Generate binary sequences and download them as a text file
    for further analysis or experimentation.
    """)

    download_n = st.slider(
        "Select number of bits to download",
        100, 10000, 1000, 100,
        key="download_slider"
    )

    generator_type = st.selectbox(
        "Select generator",
        ["Classical", "Quantum Simulation"]
    )

    if st.button("Generate Downloadable Bits"):

        if generator_type == "Classical":
            bits = np.random.randint(0, 2, download_n)
        else:
            bits = np.random.choice(
                [0, 1], size=download_n, p=[0.5, 0.5]
            )

        bit_string = "".join(map(str, bits))

        st.write("Generated", download_n, "bits.")

        st.download_button(
            label="Download Bits as TXT",
            data=bit_string,
            file_name="q_random_bits.txt",
            mime="text/plain"
        )
