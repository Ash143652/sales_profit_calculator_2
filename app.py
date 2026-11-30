import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Sales & Profit Calculator",
    page_icon="📊",
    layout="centered"
)

# Application title
st.title("📊 Sales & Profit Calculator")
st.write("Calculate your business revenue, expenses and profit.")

st.divider()

# Product information
st.subheader("Product Information")

product = st.text_input("Product Name")

col1, col2 = st.columns(2)

with col1:
    selling_price = st.number_input(
        "Selling Price per Product (RUB)",
        min_value=0.0,
        value=50000.0,
        step=100.0
    )

with col2:
    purchase_cost = st.number_input(
        "Purchase Cost per Product (RUB)",
        min_value=0.0,
        value=25000.0,
        step=100.0
    )

quantity = st.number_input(
    "Quantity Sold",
    min_value=0,
    value=12,
    step=1
)

other_expenses = st.number_input(
    "Other Expenses (RUB)",
    min_value=0.0,
    value=0.0,
    step=100.0
)

st.divider()

# Calculate button
if st.button("Calculate Profit", type="primary"):

    if not product.strip():
        st.warning("Please enter a product name.")

    elif quantity <= 0:
        st.warning("Quantity must be greater than zero.")

    else:
        # Business calculations
        revenue = selling_price * quantity

        product_expenses = purchase_cost * quantity

        total_expenses = product_expenses + other_expenses

        profit = revenue - total_expenses

        st.subheader("Business Report")

        # Display results
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Revenue",
                f"{revenue:,.2f} RUB"
            )

        with col2:
            st.metric(
                "Total Expenses",
                f"{total_expenses:,.2f} RUB"
            )

        st.metric(
            "Net Profit",
            f"{profit:,.2f} RUB"
        )

        if revenue > 0:
            profit_margin = (profit / revenue) * 100

            st.metric(
                "Profit Margin",
                f"{profit_margin:.2f}%"
            )
        else:
            st.info("Profit margin cannot be calculated because revenue is zero.")

        # Business status
        if profit > 0:
            st.success("Your business is profitable!")

        elif profit == 0:
            st.info("Your business is breaking even.")

        else:
            st.error("Your business is operating at a loss.")
