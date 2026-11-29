import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as PAX_FORMAT
st.title("CDF's Derivative : PDF")
import matplotlib.pyplot as plt


# Create a histogram using Matplotlib
fig, ax = plt.subplots()
# ax.hist(data, bins=20, color='skyblue', edgecolor='black')
# ax.set_title("Histogram Example")

x=np.linspace(0,6,1000)
plt.figure(figsize=(18,9))
y1=x/18
y2=x**2/36

df=pd.DataFrame({"X_input":x,"Y1_Oupt_PDF":y1,"Y2_Outpu_CDF":y2})
st.dataframe(df)

ax.set_ylim(0,1.1)
ax.set_xlim(0,8)
ax.set_yticks(np.arange(0,1.1,0.05))
ax.plot(x,y1)
ax.plot(x,y2)
ax.axhline(1/3,ls="--",color="red")
ax.axvline(6,ls="--")
ax.plot(6,1/3,marker="*",ms=30,mec="black")
ax.annotate("""$CDF=\\frac{x^2}{36}$
$PDF=\\frac{x}{18} $
PDF Derivative is PDF
            """,size=15,bbox=dict(boxstyle="sawtooth,pad=0.4",facecolor="yellow"),
            xy=(0.5,0.66))
ax.set_title(x=0.35,size=20,label="CDF differentitaion PDF",color="red")

st.pyplot(fig)

fig1, ax = plt.subplots()


ax.set_xlim(0,0.45)
ax.hist(y1,cumulative=True,color="cyan",edgecolor="black")

# # Display the plot in Streamlit
st.pyplot(fig1)
