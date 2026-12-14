
import streamlit as st
import csv
import io

st.set_page_config(
    page_title="EnergyChem AI",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ EnergyChem AI")
st.subheader("Intelligent Industrial Problem Analyzer")
st.write(
    "A computational tool for identifying industrial energy problems "
    "and estimating possible energy savings."
)

st.info(
    "This prototype uses transparent keyword-based analysis and "
    "engineering calculations. It does not physically detect faults "
    "or use a trained AI model."
)

st.header("1. Intelligent Industrial Problem Analyzer")

problem = st.text_area(
    "Describe the industrial problem:",
    placeholder=(
        "Example: Our factory compressor consumes high electricity "
        "and we suspect air leakage."
    ),
    height=120
)

if st.button("🔍 Analyze Industrial Problem", type="primary"):
    if not problem.strip():
        st.warning("Please describe an industrial problem first.")
    else:
        description = problem.lower()

        categories = {
            "Compressed-air leakage": [
                "leak", "air leakage", "compressor", "compressed air",
                "air loss", "pressure drop"
            ],
            "Boiler and steam energy": [
                "boiler", "steam", "fuel", "furnace", "combustion"
            ],
            "Cooling and refrigeration": [
                "cooling", "chiller", "refrigerator",
                "refrigeration", "temperature"
            ],
            "Electrical energy consumption": [
                "electricity", "electric", "motor", "power consumption",
                "high energy bill", "energy consumption"
            ],
            "Water and process wastage": [
                "water wastage", "water loss", "wastewater",
                "effluent", "water consumption"
            ]
        }

        matched_category = "General industrial problem"

        for category, keywords in categories.items():
            if any(word in description for word in keywords):
                matched_category = category
                break

        st.success("Problem analysis completed!")
        st.subheader("Identified problem category")
        st.write("**" + matched_category + "**")

        suggestions = {
            "Compressed-air leakage": [
                "Inspect pipes, joints, valves and hose connections.",
                "Measure compressor electrical power and operating hours.",
                "Record operating pressure and pressure at the end use.",
                "Conduct a proper compressed-air leak survey."
            ],
            "Boiler and steam energy": [
                "Record fuel consumption and steam production.",
                "Check insulation and steam-line leakage.",
                "Review boiler efficiency and flue-gas measurements.",
                "Inspect condensate recovery."
            ],
            "Cooling and refrigeration": [
                "Record cooling load and operating hours.",
                "Measure electricity consumption.",
                "Check insulation and temperature settings.",
                "Inspect heat exchangers and maintenance condition."
            ],
            "Electrical energy consumption": [
                "Record electrical power and operating hours.",
                "Identify equipment with high energy consumption.",
                "Check motor loading and operating efficiency.",
                "Compare energy use before and after improvements."
            ],
            "Water and process wastage": [
                "Measure water input and wastewater output.",
                "Inspect pipes, valves and process equipment.",
                "Identify opportunities for water reuse.",
                "Record process operating conditions."
            ],
            "General industrial problem": [
                "Describe the affected equipment and process.",
                "Record energy, material or water consumption.",
                "Measure operating hours and process conditions.",
                "Compare actual performance with the expected performance."
            ]
        }

        st.subheader("Suggested investigation")
        for item in suggestions[matched_category]:
            st.write("• " + item)

        st.caption(
            "These are preliminary suggestions. Confirm the problem "
            "with measurements and a qualified industrial specialist."
        )

st.divider()

st.header("2. Compressed-Air Energy Calculator")
st.write(
    "Enter measured plant information to estimate annual energy use, "
    "leakage-associated energy and potential savings."
)

col1, col2 = st.columns(2)

with col1:
    power = st.number_input(
        "Average electrical input power (kW)",
        min_value=0.1, value=30.0, step=1.0
    )
    hours = st.number_input(
        "Operating hours per day",
        min_value=0.1, max_value=24.0, value=12.0
    )
    days = st.number_input(
        "Operating days per year",
        min_value=1, max_value=366, value=300
    )
    tariff = st.number_input(
        "Electricity tariff (₹/kWh)",
        min_value=0.0, value=8.0
    )

with col2:
    pressure = st.number_input(
        "Current operating pressure (bar gauge)",
        min_value=0.0, value=7.0
    )
    required_pressure = st.number_input(
        "Minimum required end-use pressure (bar gauge)",
        min_value=0.0, value=6.0
    )
    leakage_share = st.slider(
        "Assessed leakage-associated electricity share (%)",
        min_value=0, max_value=100, value=15
    )
    recovery = st.slider(
        "Expected recovery of leakage-associated energy (%)",
        min_value=0, max_value=100, value=70
    )

investment = st.number_input(
    "Estimated repair investment (₹)",
    min_value=0, value=30000, step=1000
)

if st.button("Calculate Energy and Savings", type="primary"):
    annual_energy = power * hours * days
    annual_cost = annual_energy * tariff

    leakage_energy = annual_energy * leakage_share / 100
    recovered_energy = leakage_energy * recovery / 100
    savings = recovered_energy * tariff

    remaining_energy = annual_energy - recovered_energy
    remaining_cost = remaining_energy * tariff

    st.subheader("Estimated results")

    a, b, c = st.columns(3)
    a.metric("Annual energy use", f"{annual_energy:,.0f} kWh")
    b.metric("Annual electricity cost", f"₹{annual_cost:,.0f}")
    c.metric("Potential annual savings", f"₹{savings:,.0f}")

    d, e, f = st.columns(3)
    d.metric("Leakage-associated energy", f"{leakage_energy:,.0f} kWh")
    e.metric("Potential energy recovery", f"{recovered_energy:,.0f} kWh")
    f.metric("Projected annual energy", f"{remaining_energy:,.0f} kWh")

    st.subheader("Energy comparison")
    st.write("Estimated current annual energy consumption")
    st.progress(1.0)
    st.write("Projected annual energy after the assumed recovery")
    st.progress(
        min(1.0, remaining_energy / annual_energy)
        if annual_energy > 0 else 0.0
    )

    st.subheader("Financial analysis")
    st.write(f"**Current annual cost:** ₹{annual_cost:,.2f}")
    st.write(f"**Projected annual cost:** ₹{remaining_cost:,.2f}")
    st.write(f"**Estimated annual savings:** ₹{savings:,.2f}")

    if savings > 0 and investment > 0:
        payback_months = investment / savings * 12
        st.write(
            f"**Simple payback period:** {payback_months:.1f} months"
        )
    elif investment == 0:
        st.write("**Simple payback period:** No repair investment entered.")
    else:
        st.write("**Simple payback period:** Cannot be calculated.")

    st.subheader("Pressure review")
    if pressure > required_pressure:
        st.warning(
            "Current pressure is above the entered minimum end-use "
            "pressure. Review the pressure requirement and system losses "
            "with a qualified specialist before making changes."
        )
    elif pressure < required_pressure:
        st.warning(
            "Current pressure is below the entered minimum end-use "
            "pressure. Investigate pressure losses and equipment needs."
        )
    else:
        st.success(
            "Current pressure matches the entered minimum end-use pressure."
        )

    st.subheader("Recommended next steps")
    st.write("1. Conduct a compressed-air leak survey.")
    st.write("2. Repair confirmed leaks and inspect connections.")
    st.write("3. Review pressure settings and system controls.")
    st.write("4. Repeat measurements to verify actual energy savings.")

    st.caption(
        "Important: The leakage share and recovery percentage are "
        "user-entered assumptions, not automatic leak measurements. "
        "Actual savings must be verified using plant data."
    )

    report = [
        ["Parameter", "Value"],
        ["Annual energy (kWh)", annual_energy],
        ["Annual cost (INR)", annual_cost],
        ["Leakage-associated energy (kWh)", leakage_energy],
        ["Potential recovered energy (kWh)", recovered_energy],
        ["Potential annual savings (INR)", savings],
        ["Projected annual energy (kWh)", remaining_energy]
    ]

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerows(report)

    st.download_button(
        "📥 Download Calculation Report (CSV)",
        data=output.getvalue(),
        file_name="energychem_report.csv",
        mime="text/csv"
    )

st.divider()
st.caption("EnergyChem AI | CHEM INNOVA | Software Prototype")
