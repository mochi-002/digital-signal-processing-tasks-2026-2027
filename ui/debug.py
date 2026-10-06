import streamlit as st


def render_debuger():
    st.divider()
    st.subheader("Debug: Session State")

    st.write("### Signals")

    for name, signal in st.session_state.signals.items():
        st.write(f"**{name}**")
        st.write(
            {
                "name": signal.name,
                "type": signal.signal_type,
                "periodic": signal.is_periodic,
                "samples": signal.samples,
                "indices": signal.indices,
                "values": signal.values,
            }
        )

    st.write("### Selected Signals")
    st.write(st.session_state.selected_signals)

    st.write("### Operation Error")
    st.write(st.session_state.operation_error)

    st.write("### Other State")
    st.write(
        {
            "pending_removal": st.session_state.pending_removal,
            "uploader_key": st.session_state.uploader_key,
        }
    )
