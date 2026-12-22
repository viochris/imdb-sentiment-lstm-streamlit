# ==============================================================================
# 0. REQUIRED LIBRARIES & DEPENDENCIES
# ==============================================================================
# --- Third-Party Utility Libraries ---
import pandas as pd
import plotly.express as px

# --- Web Dashboard Framework ---
import streamlit as st

# --- Local Module Imports ---
# Import custom LSTM inference and session state helper functions from 'function.py'.
from function import (
    analyze_with_lstm,
    init_state,
    clear_status
)


# ==============================================================================
# 1. PAGE CONFIGURATION & SESSION STATE
# ==============================================================================
# Configure the initial settings for the Streamlit web application.
# NOTE: 'st.set_page_config' must be the very first Streamlit command executed in the script.
# We set a custom title and icon that will appear on the user's browser tab.
st.set_page_config(
    page_title="IMDB Sentiment AI",
    page_icon="🎬",
    layout="centered"
)

# Display the main header title of the web dashboard.
st.title("🎬 IMDB Movie Review Sentiment Analyzer")

# Provide a brief, user-friendly description of the application's capabilities using markdown formatting.
st.markdown(
    "Welcome to the Sentiment Analysis Dashboard! "
    "You can evaluate movie reviews as either **Positive** or **Negative** "
    "using a custom-trained **LSTM** neural network."
)

# Initialize required session state variables before rendering interactive components.
init_state()


# ==============================================================================
# 2. MAIN LAYOUT: TABS FOR DIFFERENT INPUT METHODS
# ==============================================================================
# Divide the main user interface into two separate tabs to handle different user workflows:
# 1. 'Single Text Input' is designed for manual typing and analyzing one review at a time.
# 2. 'Batch Processing' allows users to upload a dataset and process multiple reviews simultaneously.
tab_text, tab_df = st.tabs(["📝 Single Text Input", "📊 Batch Processing (CSV/Excel)"])


# ==============================================================================
# 3. TAB 1: SINGLE TEXT INPUT ANALYSIS
# ==============================================================================
with tab_text:
    # Render a text area for the user to input a single movie review.
    # We provide a descriptive label, placeholder, and tooltip (help) for better UX.
    text_input = st.text_area(
        "📝 Enter your movie review here:",
        placeholder="Type a review in English (e.g., 'The cinematography was absolutely fantastic!')",
        help="The AI will process the text entered here and predict whether the sentiment is positive or negative."
    )

    # Render the submission button spanning the full width of the container.
    process_btn = st.button(
        "Analyze Text",
        help="Click to evaluate the sentiment using the LSTM model.",
        use_container_width=True,
        key="btn_tab_text"
    )

    # Trigger the analysis only if the user has entered text AND clicked the button.
    if text_input.strip() and process_btn:

        # Display a loading spinner while the model performs inference.
        with st.spinner("🧠 Analyzing sentiment... Please wait."):

            # --- Safe Execution Block (Try-Except) ---
            try:
                # --- LSTM Model Inference ---
                # The LSTM expects a list of strings as input.
                prediction_result = analyze_with_lstm([text_input])

                # Extract the scalar probability score from the 2D numpy array.
                raw_score = float(prediction_result[0][0])

                # Determine the sentiment label and actual confidence score based on a 0.5 threshold.
                if raw_score >= 0.5:
                    label = "Positive"
                    score = raw_score
                else:
                    label = "Negative"
                    score = 1.0 - raw_score

                # --- Display Results ---
                # Present the original text and the final prediction cleanly using Markdown and colored boxes.
                st.markdown("### 📊 Analysis Result")
                st.markdown(f"**Input Text:** _{text_input}_")

                # Use conditional formatting: Green box for Positive, Red box for Negative.
                # Confidence score is mathematically formatted directly into a readable percentage.
                if "Positive" in label:
                    st.success(f"**Sentiment:** {label}  \n**Confidence Score:** {score:.2%}")
                else:
                    st.error(f"**Sentiment:** {label}  \n**Confidence Score:** {score:.2%}")

            # --- Comprehensive Error Handling Block ---
            except Exception as e:
                # Convert the error message to lowercase for easier keyword matching
                error_msg = str(e).lower()

                # Handle mathematical/shape issues (e.g., wrong array dimensions)
                if isinstance(e, ValueError):
                    st.error(f"❌ **Value Error:** The AI encountered an invalid data shape or value during prediction. \n\n_Details: {e}_")

                # Handle data type mismatches (e.g., expecting string but got int/None)
                elif isinstance(e, TypeError):
                    st.error(f"❌ **Type Error:** There is a mismatch in the expected input format. \n\n_Details: {e}_")

                # Handle array extraction failures (common in LSTM 2D array slicing)
                elif isinstance(e, IndexError):
                    st.error(f"❌ **Index Error:** Failed to extract the prediction score. The model returned an unexpected array structure. \n\n_Details: {e}_")

                # Handle missing dictionary keys
                elif isinstance(e, KeyError):
                    st.error(f"❌ **Key Error:** A required key was missing during prediction. \n\n_Details: {e}_")

                # Handle missing object properties
                elif isinstance(e, AttributeError):
                    st.error(f"❌ **Attribute Error:** An internal object is missing a required property or method. \n\n_Details: {e}_")

                # Handle deep backend crashes (TensorFlow/Keras engine failures)
                elif isinstance(e, RuntimeError):
                    st.error(f"❌ **Runtime Error:** The underlying Machine Learning engine encountered a critical execution failure. \n\n_Details: {e}_")

                # Handle Server Resource / Out of Memory (OOM) issues
                elif "memory" in error_msg or "oom" in error_msg:
                    st.error("❌ **Out of Memory:** The text is too large to process or the server is currently overloaded. Please try a shorter review.")

                # Ultimate fallback for any unmapped errors
                else:
                    st.error(f"❌ **Unexpected System Error:** An unknown error occurred while running the LSTM model. \n\n_Details: {e}_")

    # Display an alert if the user attempts to analyze an empty text box.
    # This prevents backend prediction errors and enforces valid data input.
    elif process_btn and not text_input.strip():
        st.warning(
            "Action Required: Please enter a movie review before clicking the analyze button.",
            icon="⚠️"
        )

    # Display a default, idle state message when the application first loads or is cleared.
    # We use 'st.info' to provide a friendly, quick-start guide for new users,
    # outlining the simple two-step process to use the application.
    elif not process_btn and not text_input.strip():
        st.info(
            "**Quick Start Guide:**\n"
            "1. Type your English movie review in the text box above.\n"
            "2. Click the **'Analyze Text'** button to see the AI's sentiment prediction.",
            icon="💡"
        )


# ==============================================================================
# 4. TAB 2: BATCH PROCESSING (DATAFRAME)
# ==============================================================================
with tab_df:
    # Render a file uploader widget restricted to CSV and Excel formats.
    # This allows users to process hundreds or thousands of reviews simultaneously.
    df_input = st.file_uploader(
        "📂 Upload your dataset (CSV or Excel)",
        type=["csv", "xlsx"],
        on_change=clear_status,
        help="Upload a file containing a column named 'review'. The AI will analyze every row in that column."
    )

    # Proceed only if the user has successfully uploaded a file.
    if df_input is not None:

        # Determine the file type based on the extension and read it into a Pandas DataFrame.
        if df_input.name.lower().endswith(".csv"):
            df = pd.read_csv(df_input)
        elif df_input.name.lower().endswith(".xlsx"):
            df = pd.read_excel(df_input)

        # Determine the file type based on the extension and read it into a Pandas DataFrame.
        try:
            if df_input.name.lower().endswith(".csv"):
                df = pd.read_csv(df_input)
            elif df_input.name.lower().endswith(".xlsx"):
                df = pd.read_excel(df_input)
        except Exception as e:
            st.error(f"❌ **File Error:** The file could not be read. \n\n_Details: {e}_")
            st.stop()

        # CRITICAL VALIDATION: Ensure the dataset contains the required target column.
        # This prevents the application from crashing if a user uploads an incompatible file.
        if "review" not in df.columns:
            st.error("❌ Invalid dataset! Could not find a column named **'review'**. Please check your file and try again.")
        else:
            # Drop rows with missing or whitespace-only reviews and reset the index.
            df = df.dropna(subset=["review"])
            df = df[df["review"].astype(str).str.strip() != ""].reset_index(drop=True)

            # Guard against empty datasets after filtering to prevent model inference errors.
            if df.empty:
                st.warning("No valid reviews found in the 'review' column after removing empty rows.", icon="⚠️")
                st.stop()

            # Extract the 'review' column, cast entries to strings (e.g., to handle numeric values),
            # and convert it into a Python list for batch inference.
            df_text = df["review"].astype(str).to_list()

            # Render the execution button for batch processing.
            process_btn_df = st.button(
                "Analyze Entire Dataset",
                help="Click to run sentiment analysis on all rows. This may take a moment for large files.",
                use_container_width=True,
                key="btn_tab_df"
            )

            # Trigger the batch analysis only when the button is clicked.
            if process_btn_df:

                # --- Safe Execution Block (Try-Except) ---
                try:
                    # Display a loading spinner to inform the user that a heavy background process is running.
                    with st.spinner("⏳ Analyzing entire dataset... Please do not close this page."):
                        # The LSTM model processes the entire list of strings and returns an array of probabilities.
                        prediction_result = analyze_with_lstm(df_text)

                        # Determine sentiment labels based on the standard 0.5 decision threshold.
                        df["Sentiment"] = ["Positive" if float(score[0]) >= 0.5 else "Negative" for score in prediction_result]

                        # Extract and adjust scores as PURE FLOATS (0.0 to 1.0) to ensure the Plotly histogram renders correctly.
                        # If Positive (>=0.5), use the raw score. If Negative (<0.5), use (1.0 - raw score).
                        df["Confidence"] = [
                            float(score[0]) if float(score[0]) >= 0.5
                            else 1.0 - float(score[0])
                            for score in prediction_result
                        ]

                    # Save the processed DataFrame to the Streamlit session state so it persists across UI refreshes.
                    st.session_state.result = df

                # --- Comprehensive Error Handling Block ---
                except Exception as e:
                    # Convert the error message to lowercase for easier keyword matching
                    error_msg = str(e).lower()

                    # Handle Data Size / Memory issues (Very common in batch processing)
                    if isinstance(e, MemoryError) or "memory" in error_msg or "oom" in error_msg:
                        st.error("❌ **Out of Memory:** The uploaded dataset is too large to process at once. Please split your CSV/Excel file into smaller batches and try again.")

                    # Handle mathematical/shape issues (e.g., wrong array dimensions)
                    elif isinstance(e, ValueError):
                        st.error(f"❌ **Value Error:** The AI encountered an invalid data shape or value during batch prediction. \n\n_Details: {e}_")

                    # Handle data type mismatches (e.g., expecting string but got int/None)
                    elif isinstance(e, TypeError):
                        st.error(f"❌ **Type Error:** There is a mismatch in the expected input format from the dataset. \n\n_Details: {e}_")

                    # Handle array extraction failures (e.g., slicing an empty array)
                    elif isinstance(e, IndexError):
                        st.error(f"❌ **Index Error:** Failed to extract the prediction scores. The model returned an unexpected array structure. \n\n_Details: {e}_")

                    # Handle missing DataFrame columns or dictionary keys
                    elif isinstance(e, KeyError):
                        st.error(f"❌ **Key Error:** A required column or dictionary key was missing during batch processing. \n\n_Details: {e}_")

                    # Handle missing object properties
                    elif isinstance(e, AttributeError):
                        st.error(f"❌ **Attribute Error:** An internal object is missing a required property or method. \n\n_Details: {e}_")

                    # Handle deep backend crashes (TensorFlow/Keras engine failures)
                    elif isinstance(e, RuntimeError):
                        st.error(f"❌ **Runtime Error:** The underlying Machine Learning engine encountered a critical execution failure during batch processing. \n\n_Details: {e}_")

                    # Ultimate fallback for any unmapped errors
                    else:
                        st.error(f"❌ **Unexpected System Error:** An unknown error occurred while processing the dataset with the LSTM model. \n\n_Details: {e}_")

            # --- Display Results & Visualizations ---
            # Safely check if the 'result' key exists in session_state and contains data
            if "result" in st.session_state and st.session_state.result is not None:
                try:
                    # --- 1. Display the Processed Dataset ---
                    st.markdown("### 📊 Batch Analysis Result")
                    st.markdown("Previewing the first 5 rows of your processed dataset:")

                    # Render an interactive dataframe preview for the user
                    st.dataframe(
                        st.session_state.result.head().style.format({
                            "Confidence": "{:.2%}"
                        })
                    )

                    # --- 2. Export & Download ---
                    # Convert the Pandas DataFrame back into a CSV byte string (excluding the index)
                    csv_data = st.session_state.result.to_csv(index=False).encode("utf-8")

                    # Render a sleek download button to allow the user to save the generated data
                    st.download_button(
                        label="⬇️ Download Processed CSV",
                        data=csv_data,
                        file_name="sentiment_analysis_results.csv",
                        mime="text/csv",
                        use_container_width=True
                    )

                    # --- Data Visualization (Dashboard Charts) ---
                    # Render a horizontal divider to cleanly separate the data table from the charts
                    st.divider()
                    st.markdown("### 📈 Sentiment Analytics Dashboard")

                    # Split the layout into two equal horizontal columns for a side-by-side dashboard look
                    col1, col2 = st.columns(2)

                    # --- 3. Sentiment Distribution (Donut Chart) ---
                    with col1:
                        # Safely verify that the 'Sentiment' column exists before plotting
                        if "Sentiment" in st.session_state.result.columns:
                            # Group the data to count positive and negative reviews
                            sentiment_counts = st.session_state.result["Sentiment"].value_counts().reset_index()
                            sentiment_counts.columns = ["Sentiment", "Count"]

                            # Generate an interactive Plotly Donut Chart (hole=0.4 creates the donut effect)
                            fig_pie = px.pie(
                                sentiment_counts,
                                names="Sentiment",
                                values="Count",
                                title="Proportion of Sentiments",
                                hole=0.4,
                                color="Sentiment",
                                color_discrete_map={"Positive": "#00CC96", "Negative": "#EF553B"}
                            )
                            st.plotly_chart(fig_pie, use_container_width=True)

                    # --- 4. Confidence Score Distribution (Histogram) ---
                    with col2:
                        # Safely verify that the 'Confidence' column exists before plotting
                        if "Confidence" in st.session_state.result.columns:
                            # Generate an interactive Plotly histogram to visualize AI confidence
                            fig_hist = px.histogram(
                                st.session_state.result,
                                x="Confidence",
                                title="AI Confidence Distribution",
                                nbins=20,
                                color_discrete_sequence=["#636EFA"]
                            )

                            # Update the axes labels for maximum clarity
                            fig_hist.update_layout(
                                xaxis_title="Confidence Score (0.0 to 1.0)",
                                yaxis_title="Number of Reviews"
                            )
                            st.plotly_chart(fig_hist, use_container_width=True)

                # --- Comprehensive Error Handling for UI and Charts ---
                except Exception as e:
                    # Convert the error message to lowercase for easier keyword matching
                    error_msg = str(e).lower()

                    # Handle missing columns required for the charts (e.g., Sentiment or Confidence)
                    if isinstance(e, KeyError):
                        st.error(f"❌ **Key Error:** A required column is missing from the dataset. The charts could not be generated. \n\n_Details: {e}_")

                    # Handle data formatting issues (e.g., trying to plot strings as mathematical ranges)
                    elif isinstance(e, ValueError):
                        st.error(f"❌ **Value Error:** Encountered an invalid value format while generating the charts. \n\n_Details: {e}_")

                    # Handle mismatch in data types during plotting
                    elif isinstance(e, TypeError):
                        st.error(f"❌ **Type Error:** Data type mismatch encountered during visualization rendering. \n\n_Details: {e}_")

                    # Handle memory overflow if the dataframe is excessively large for the browser to render
                    elif "memory" in error_msg or "oom" in error_msg:
                        st.error("❌ **Out of Memory:** The processed data is too large to render in the browser dashboard. However, your data is safe. Please use the download button to view the results locally.")

                    # Fallback for any unexpected UI or Plotly rendering errors
                    else:
                        st.error(f"❌ **Display Error:** An unexpected error occurred while trying to render the dashboard components. \n\n_Details: {e}_")
