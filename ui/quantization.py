import streamlit as st

import helpers.session as session


def render_quantization_table():
    """Render the quantization results of the selected quantized signals."""
    for name in session.get_selected_signal_names():
        result = session.get_quantization_result(name)

        if result is None:
            continue

        st.subheader(f"Quantization Results: {name}")

        col1, col2 = st.columns(2)
        col1.metric("Step size (Δ)", f"{result['Quantization step size']:.6g}")
        col2.metric("Average error power", f"{result['Average error power']:.6g}")

        st.dataframe(
            {
                "Interval": result["Interval indices"],
                "Encoded": result["Codes"],
                "Quantized": result["Quantized signal"].values,
                "Error": result["Quantization error"],
            },
            width="stretch",
            hide_index=True,
        )
