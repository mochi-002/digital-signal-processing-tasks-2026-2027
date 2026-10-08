"""
Helpers for processing uploaded signal files.
"""

import os

import helpers.signal_io as signal_io
import helpers.session as session


def process_uploaded_files(uploaded_files):
    """Process and add uploaded signal files to the session state."""
    session.set_upload_errors([])

    for uploaded_file in uploaded_files:
        try:
            content = uploaded_file.getvalue().decode("utf-8")
            signal_name = os.path.splitext(uploaded_file.name)[0]

            signal = signal_io.read_signal(content, signal_name)

            session.add_signal(
                signal_name,
                signal,
                select=True,
            )

        except ValueError as error:
            session.add_upload_error(f"Error processing {uploaded_file.name}: {error}")

    session.increment_uploader_key()
