import streamlit as st
import pandas as pd
import sqlite3
conn = sqlite3.connect('example.db')

st.header("Hello World")
st.write("This is a simple Streamlit app that connects to a SQLite database and displays data from a table.")