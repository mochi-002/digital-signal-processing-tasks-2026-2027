import streamlit as st

import helpers.session as session


def render_quantization_table():
    """Render the last quantization result as a table."""
    result = session.get_quantization_result()

    if result is None:
        return

    st.subheader("Quantization Results")
    st.dataframe(
        {
            "Interval": result.interval_indices,
            "Encoded": result.encoded_values,
            "Quantized": result.quantized_values,
            "Error": result.errors,
        },
        width="stretch",
        hide_index=True,
    )
