import pandas as pd

st.title("Bank Stocks of the Philippines")
st.header("Their prices")

stock_data = pd.DataFrame({"Stock Name" : ["BPI", "BDO", "MBT"],
                          "Prices" : [96, 124, 62]})
st.dataframe(data=stock_data)
sector = st.sidebar.selectbox(label="Which sector do you like to check?", options = 
                              ["Banks", "Electricity","Land", "Water"])

threshold = st.slider(label = "Minimum Stock Price", 
                      min_value = 0,
                      max_value = 2,000,
                      value = 50)

filtered = stock_data[stock_data["Prices"] >= threshold]
st.dataframe(data = filtered)

st.bar_chart(data=filtered.set_index("Stock Name", "Prices")
                           
