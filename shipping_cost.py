# Refactored Code: Shipping Cost (Replace Conditional with Lookup)

DEFAULT_RATE = 400
SHIPPING_RATES = {
    "Peshawar": 100,
    "Lahore": 250,
    "Karachi": 300,
}


def shipping_cost(city):
    return SHIPPING_RATES.get(city, DEFAULT_RATE)


# Re-run the same tests after refactoring
assert shipping_cost("Peshawar") == 100
assert shipping_cost("Lahore") == 250
assert shipping_cost("Karachi") == 300
assert shipping_cost("Quetta") == 400
print("Refactored Code: Tests still pass after refactoring")
