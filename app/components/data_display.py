# components/data_display.py

# Placeholder content

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def display_outputs(response):
    st.markdown("---")
    st.markdown("### 📊 Additional Insights")

    # Weather Forecast (example)
    if "weather_forecast" in response:
        st.markdown("#### 🌦️ Weather Forecast")
        fig, ax = plt.subplots()
        ax.plot(response["weather_forecast"]["day"], response["weather_forecast"]["rainfall"])
        ax.set_ylabel("Rainfall (mm)")
        ax.set_xlabel("Day")
        st.pyplot(fig)

    # Mandi Prices
    if "price_table" in response:
        st.markdown("#### 🏷️ Mandi Prices")
        df = pd.DataFrame(response["price_table"])
        st.dataframe(df)

    # Recommendations
    if "advice_pdf" in response:
        st.markdown("#### 📄 Downloadable Advice")
        st.download_button("Download Advice", response["advice_pdf"], file_name="KrishiGPT_Advice.pdf")
